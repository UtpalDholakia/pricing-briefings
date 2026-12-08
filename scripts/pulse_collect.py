#!/usr/bin/env python3
"""Collect script-mode price pulse series (AGENTS.md section 18, Spec H section 4.2).

Reads the official series in _data/pulse/registry.yml whose collection_mode is 'script'
and appends one entry per series to this ISO week's file in _data/pulse/observations/,
but only when the source has published a reference period not already on file.
Never copies a price forward: no new period, no entry.

Sources (official data published for automated use only):
  eia  EIA open data. Uses the API when EIA_API_KEY is set, otherwise the series'
       history spreadsheet (needs xlrd).
  bls  BLS Public Data API v2 (BLS_API_KEY optional; without it BLS allows a small
       number of requests a day, which is plenty for a weekly run).

Usage:
    python3 scripts/pulse_collect.py              # collect and write this week's file
    python3 scripts/pulse_collect.py --dry-run    # fetch and print, write nothing
    python3 scripts/pulse_collect.py --all        # ignore the 'added' week (testing only; implies --dry-run)

Needs Python 3.9+, PyYAML, and xlrd for the EIA spreadsheet route.
"""
import datetime
import glob
import json
import os
import sys
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join(ROOT, "_data/pulse/registry.yml")
OBS_DIR = os.path.join(ROOT, "_data/pulse/observations")
TZ = ZoneInfo("America/Chicago")
UA = "pricing-briefings price pulse (https://github.com/utpaldholakia/pricing-briefings)"


def iso_week(d):
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def get(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


# ------------------------------------------------------------------ sources
def fetch_eia(code):
    """Return (reference_period 'YYYY-MM-DD', value, source_url) for the latest weekly reading."""
    key = os.environ.get("EIA_API_KEY")
    if key:
        url = f"https://api.eia.gov/v2/seriesid/PET.{code}.W?api_key={urllib.parse.quote(key)}"
        data = json.loads(get(url))["response"]["data"]
        rows = [(r["period"], float(r["value"])) for r in data if r.get("value") is not None]
        period, value = max(rows)
        public = f"https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s={code}&f=W"
        return period, value, public
    import xlrd  # only needed for the spreadsheet route
    url = f"https://www.eia.gov/dnav/pet/hist_xls/{code}w.xls"
    return (*parse_eia_xls(get(url), xlrd), url)


def parse_eia_xls(content, xlrd):
    """EIA history spreadsheets: sheet 'Data 1', a date column (Excel serial) and a value column."""
    book = xlrd.open_workbook(file_contents=content)
    sheet = book.sheet_by_name("Data 1") if "Data 1" in book.sheet_names() else book.sheet_by_index(1)
    rows = []
    for i in range(sheet.nrows):
        a, b = sheet.cell(i, 0), sheet.cell(i, 1)
        if a.ctype == xlrd.XL_CELL_DATE and b.ctype == xlrd.XL_CELL_NUMBER:
            d = xlrd.xldate_as_datetime(a.value, book.datemode).date()
            rows.append((d.isoformat(), float(b.value)))
    if not rows:
        raise ValueError("no dated values found in the EIA spreadsheet")
    return max(rows)


def fetch_bls(code):
    """Return (reference_period 'YYYY-MM', value, source_url) for the latest monthly value."""
    q = {"latest": "true"}
    if os.environ.get("BLS_API_KEY"):
        q["registrationkey"] = os.environ["BLS_API_KEY"]
    url = f"https://api.bls.gov/publicAPI/v2/timeseries/data/{code}?{urllib.parse.urlencode(q)}"
    payload = json.loads(get(url))
    if payload.get("status") != "REQUEST_SUCCEEDED":
        raise ValueError(f"BLS status {payload.get('status')}: {payload.get('message')}")
    rows = []
    for r in payload["Results"]["series"][0]["data"]:
        p = r.get("period", "")
        if p.startswith("M") and p != "M13" and r.get("value") not in (None, "", "-"):
            rows.append((f"{r['year']}-{p[1:]}", float(r["value"])))
    if not rows:
        raise ValueError("no monthly values returned")
    period, value = max(rows)
    return period, value, f"https://data.bls.gov/timeseries/{code}"


FETCHERS = {"eia": fetch_eia, "bls": fetch_bls}


# ------------------------------------------------------------------ files
def recorded_periods():
    """series_id -> latest reference_period already on file."""
    latest = {}
    for path in sorted(glob.glob(os.path.join(OBS_DIR, "*.yml"))):
        doc = yaml.safe_load(open(path, encoding="utf-8")) or {}
        for e in doc.get("entries") or []:
            rp = e.get("reference_period")
            if rp is not None:
                sid = e.get("series_id")
                latest[sid] = max(latest.get(sid, ""), str(rp))
    return latest


def append_entries(week, entries):
    path = os.path.join(OBS_DIR, f"{week}.yml")
    block = yaml.safe_dump(entries, sort_keys=False, allow_unicode=True, default_flow_style=False)
    if not os.path.exists(path):
        text = f"week: '{week}'\nchecked_by: claude\nentries:\n" + block
    else:
        text = open(path, encoding="utf-8").read()
        doc = yaml.safe_load(text) or {}
        if list(doc)[-1:] != ["entries"]:
            raise SystemExit(f"{path}: 'entries' must be the last key so entries can be appended")
        text = text.replace("entries: []", "entries:").rstrip("\n") + "\n" + block
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


# ------------------------------------------------------------------ main
def main():
    dry = "--dry-run" in sys.argv or "--all" in sys.argv
    now = datetime.datetime.now(TZ).replace(microsecond=0)
    week = iso_week(now.date())
    series = [s for s in yaml.safe_load(open(REGISTRY, encoding="utf-8")) or []
              if s.get("collection_mode") == "script" and s.get("active") and not s.get("excluded")
              and ("--all" in sys.argv or str(s.get("added")) <= week)]
    print(f"Price pulse collection, week {week}, {len(series)} script series due")
    have = recorded_periods()
    new, skipped, failed = [], [], []
    for s in series:
        sid, src = s["series_id"], s["script_source"]
        try:
            period, value, url = FETCHERS[src["provider"]](src["series"])
        except Exception as exc:  # report and carry on; a failed read is a missing cell
            failed.append(f"{sid}: {type(exc).__name__}: {exc}")
            continue
        if period <= have.get(sid, ""):
            skipped.append(f"{sid}: {period} already on file")
            continue
        new.append({
            "series_id": sid,
            "observed_at": now.isoformat(timespec="minutes"),
            "regular_price": round(value, 3),
            "reference_period": period,
            "promo_price": None,
            "promo_type": "none",
            "promo_condition": None,
            "available": True,
            "source": url,
            "note": None,
        })
    for e in new:
        print(f"  new      {e['series_id']}: {e['regular_price']} for {e['reference_period']}")
    for line in skipped:
        print(f"  no new   {line}")
    for line in failed:
        print(f"  FAILED   {line}")
    if new and not dry:
        print("Wrote", os.path.relpath(append_entries(week, new), ROOT))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(f"### Price pulse {week}\n\n{len(new)} new, {len(skipped)} no new period, "
                     f"{len(failed)} failed\n\n" + "".join(f"- FAILED {f}\n" for f in failed))
    # A partial run is still a run; fail only when every due series failed.
    sys.exit(1 if series and len(failed) == len(series) else 0)


if __name__ == "__main__":
    main()
