#!/usr/bin/env python3
"""Validate the research base before it reaches the site build.

Usage:
    python3 scripts/validate.py            # errors fail (exit 1); warnings are printed
    python3 scripts/validate.py --firms    # also print the firm registry report
    python3 scripts/validate.py --hypotheses   # also print the hypothesis hunt report
    python3 scripts/validate.py --gaps     # also print the raw-figure gap report (AGENTS.md 6.5)
    python3 scripts/validate.py --papers   # also print the paper-notes report (AGENTS.md section 19)

Checks (AGENTS.md sections 2, 6, 8, 10, 11):
  * every YAML file under _data/ parses
  * controlled vocabularies in the trackers, the AI pricing database and the pipeline
  * briefing front matter: required keys, agent key, date matches filename, 3-15 tags, all tags in _data/tags.yml
  * case_id / related_case_id slug format
  * mechanism_codes exist in _data/mechanisms.yml
  * firm registry (_data/firms.yml): unique IDs, listed case_ids exist, aliases match at least one entry (warning)
  * question_id slugs are unique; claims (_data/claims.yml): vocabularies, every evidence ref and related
    question/dive resolves, status_history is consistent with status, confirmed_by is null or 'utpal'
  * hypotheses (_data/hypotheses.yml, AGENTS.md section 13): vocabularies, non-empty predicts and test,
    at most hypothesis_testing_cap (50) Testing, Deferred entries say what would reopen them, every evidence ref / related_claim / related question resolves, hunts consistent
    with hunt_count and last_hunted (never in the future), Graduated entries name a claim, history consistent,
    hypothesis_ids unique and never equal to a claim_id
  * raw figures (AGENTS.md 6.5): price/qty before-after come in pairs with currency/qty_unit, and magnitude_pct
    matches them; reaction_volume is retired in favour of reaction_count + reaction_measure + reaction_source
  * decisions (_data/decisions.yml, AGENTS.md section 14): kinds, refs resolve, recommendations allowed
  * earnings pricing watch (AGENTS.md section 15): company registry complete, rows use registered tickers and
    allowed values, numbers are numbers, sources typed, quotes at most 20 words
  * price pulse (_data/pulse/, AGENTS.md section 18): registry fields and vocabularies, series_id built from its
    parts, locations resolve; weekly observation files named by ISO week, never in the future, entries for
    registered active series only, observed inside the week, prices and promotions consistent, unit_price
    arithmetic; events; every 'pulse' pointer in claims and hypotheses resolves
  * paper notes (_papers/, AGENTS.md section 19): front matter vocabularies, bib_id resolves (bibliography, or the
    candidate queue for drafts), links resolve with a pointer role, proposals well formed, a checked or
    published note has a complete independent check and an evidence mapping matching the bibliography,
    body headings in order; candidate queue (_data/research/paper_candidates.yml) vocabularies and duplicates
  * technical notes (_technical_notes/, AGENTS.md section 21): required front matter, slug file name, README.txt
    beside any data and code
Needs only Python 3 and PyYAML.
"""
import datetime
import glob
import os
import re
import sys
from collections import defaultdict

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

errors, warnings = [], []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def warn(where, msg):
    warnings.append(f"{where}: {msg}")


# ---------------------------------------------------------------- vocabularies
OUTCOME = {"Ongoing", "Reversed", "Partially reversed", "Held", "Mitigated", "Unknown"}
VOCAB = {
    "_data/trackers/backlash.yml": {
        "reversed": {"Yes", "No", "Partial", "Pending", "Unknown"},
        "reaction_measure": {"petition-signatures", "news-articles-7d", "complaints-filed", "app-reviews",
                             "social-posts", "cancellations-reported", "other"},
    },
    "_data/trackers/explanations.yml": {
        "category": {"Apology", "Cost", "Capacity / market", "Pledge", "Deflect to third party",
                     "Refusal to cut", "Restraint", "Screening", "Lower list price", "Efficiency",
                     "Auditability", "Reference-point reframing", "Value / quality", "Evidence"},
        "outcome": OUTCOME,
    },
    "_data/trackers/essential_prices.yml": {
        "outcome": OUTCOME,
        "sector": {"Energy", "Tuition", "Healthcare", "Housing", "Food"},
    },
    "_data/trackers/laws.yml": {"status": {"Proposed", "Passed", "Enacted", "In force", "Vetoed",
                                           "Under challenge", "Withdrawn"}},
    "_data/trackers/stories.yml": {"status": {"Open", "Closed", "Dormant"}},
    "_data/trackers/b2b_pricing.yml": {
        "mechanism": {"seat-based", "usage-based", "credits", "flat", "outcome-based"},
        "price_type": {"list", "net", "quote"},
    },
    "_data/trackers/questions.yml": {
        "status": {"Open", "In progress", "Answered", "Dead end"},
        "priority": {"High", "Medium", "Low"},
    },
    "_data/ai_pricing/price_changes.yml": {
        "mechanism": {"per-token", "per-seat", "credits", "per-job", "outcome-based",
                      "flat-subscription", "usage-tier", "free"},
        "change_type": {"price-cut", "price-rise", "allowance-cut", "allowance-rise", "new-tier",
                        "tier-removed", "mechanism-change", "new-model", "model-retired",
                        "credit-repricing", "free-tier-change", "other"},
    },
    "_data/ai_pricing/subscriptions.yml": {
        "mechanism": {"per-token", "per-seat", "credits", "per-job", "outcome-based",
                      "flat-subscription", "usage-tier", "free"},
    },
    "_data/substack/ideas.yml": {
        "status": {"idea", "outlining", "drafting", "ready", "published", "parked", "dead"},
        "priority": {"High", "Medium", "Low"},
        "source_type": {"question", "deep-dive", "briefing", "tracker", "utpal"},
    },
}
# Section 6 case trackers: every entry should carry last_checked and follow_up_date.
CASE_TRACKERS = ["explanations", "backlash", "stories", "essential_prices", "nonwestern_pricing",
                 "hidden_increases", "laws", "ai_agents", "ai_product_pricing", "b2b_pricing"]
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATEISH = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
FIRM_FIELDS = ("firm", "firm_or_place", "provider", "who", "offer")
NOT_ENTRIES = {"providers.yml", "questions.yml"}  # registries and questions are not counted as firm entries


def as_list(data):
    """Return the list of records in a data file (list at top level, or the first list in a dict)."""
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for v in data.values():
            if isinstance(v, list):
                return v
    return []


BASKETS = {"core"}
RAW_TRACKERS = ("backlash", "explanations", "essential_prices", "hidden_increases", "b2b_pricing")
raw_report = {"computable": [], "missing": []}


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def check_raw_figures(where, r):
    """AGENTS.md 6.5: magnitude_pct is computed from the raw before/after figures when they are recorded."""
    pb, pa, qb, qa = (r.get(k) for k in ("price_before", "price_after", "qty_before", "qty_after"))
    if all(v is None for v in (pb, pa, qb, qa)):
        if r.get("magnitude_pct") is None and r.get("_tracker") in RAW_TRACKERS:
            raw_report["missing"].append(where)
        return
    for k, v in (("price_before", pb), ("price_after", pa), ("qty_before", qb), ("qty_after", qa)):
        if v is not None and not _num(v):
            err(where, f"{k} must be a plain number (put currency in currency, units in qty_unit)")
            return
    if (pb is None) != (pa is None) or (qb is None) != (qa is None):
        err(where, "raw figures come in pairs: price_before with price_after, qty_before with qty_after")
        return
    if pb is not None and not r.get("currency"):
        err(where, "price_before/price_after need currency")
    if qb is not None and not r.get("qty_unit"):
        err(where, "qty_before/qty_after need qty_unit")
    if pb is None or pb == 0 or (qb is not None and (qb == 0 or qa == 0)):
        return  # quantity alone, or zero base: no percentage can be computed
    if qb is not None:
        expected = round(((pa / qa) / (pb / qb) - 1) * 100, 1)
    else:
        expected = round((pa / pb - 1) * 100, 1)
    m = r.get("magnitude_pct")
    if m is None:
        raw_report["computable"].append((where, expected))
        warn(where, f"magnitude_pct is null but the raw figures give {expected}: set it")
    elif not _num(m) or abs(m - expected) > 0.15:
        err(where, f"magnitude_pct {m!r} does not match the raw figures ({expected})")


# ---------------------------------------------------------------- 1. YAML parses
data = {}
for path in sorted(glob.glob("_data/**/*.yml", recursive=True)):
    try:
        with open(path, encoding="utf-8") as fh:
            data[path] = yaml.safe_load(fh)
    except yaml.YAMLError as exc:
        err(path, f"YAML does not parse: {str(exc).splitlines()[0]}")

mechanisms = set()
if isinstance(data.get("_data/mechanisms.yml"), list):
    codes = [m.get("code") for m in data["_data/mechanisms.yml"]]
    mechanisms = set(codes)
    for c in codes:
        if not c or not SLUG.match(c):
            err("_data/mechanisms.yml", f"bad code {c!r}")
    if len(codes) != len(mechanisms):
        err("_data/mechanisms.yml", "duplicate codes")

# ---------------------------------------------------------------- 2. records
all_case_ids = defaultdict(list)       # case_id -> [file]
records_by_file = {}
for path, d in data.items():
    if path in ("_data/tags.yml", "_data/mechanisms.yml", "_data/firms.yml", "_data/claims.yml",
                "_data/hypotheses.yml", "_data/research/bibliography.yml", "_data/decisions.yml",
                "_data/earnings/companies.yml", "_data/substack/published.yml",
                "_data/research/paper_candidates.yml") \
            or (path.startswith("_data/pulse/") and path != "_data/pulse/registry.yml"):
        continue
    recs = as_list(d)
    records_by_file[path] = recs
    vocab = VOCAB.get(path, {})
    short = os.path.basename(path)[:-4]
    for i, r in enumerate(recs):
        if not isinstance(r, dict):
            continue
        where = f"{path}[{i}] {r.get('case_id') or r.get('id') or r.get('idea') or ''}".strip()
        r = dict(r, _tracker=short)
        for field, allowed in vocab.items():
            if field in r and r[field] is not None and str(r[field]) not in allowed:
                err(where, f"{field}={r[field]!r} not in allowed values")
        for k in ("case_id", "related_case_id"):
            v = r.get(k)
            if v is not None:
                if not isinstance(v, str) or not SLUG.match(v):
                    err(where, f"{k} {v!r} is not a lowercase slug")
                else:
                    all_case_ids[v].append(path)
        for code in r.get("mechanism_codes") or []:
            if code not in mechanisms:
                err(where, f"mechanism code {code!r} is not in _data/mechanisms.yml")
        for k in ("date", "last_checked", "follow_up_date", "outcome_date", "updated", "next_check"):
            v = r.get(k)
            if v is not None and not isinstance(v, datetime.date) and not DATEISH.match(str(v)):
                warn(where, f"{k}={v!r} is not an ISO date")
        check_raw_figures(where, r)
        if "reaction_volume" in r:
            err(where, "reaction_volume is retired: use reaction_count, reaction_measure and reaction_source (AGENTS.md 6.5)")
        if r.get("reaction_count") is not None and not (r.get("reaction_measure") and r.get("reaction_source")):
            err(where, "reaction_count needs reaction_measure and reaction_source")
        if short == "price_panel" and r.get("basket") is not None and r.get("basket") not in BASKETS:
            err(where, f"basket {r.get('basket')!r} not in {sorted(BASKETS)}")
        if short in CASE_TRACKERS:
            for k in ("last_checked", "follow_up_date"):
                if k not in r:
                    warn(where, f"missing {k}")

# ---------------------------------------------------------------- 2b. price pulse (AGENTS.md section 18)
PULSE_MODULES = {"fast-food": "ff", "grocery": "gr", "algorithmic": "al", "reference": "rf"}
PULSE_CHANNELS = {"in-store": "str", "chain-app": "app", "delivery-platform": "dlv", "online-retail": "web",
                  "marketplace": "mkt", "official-series": "off", "price-check": "pck"}
PULSE_MODES = {"agent", "script"}
PULSE_PROVIDERS = {"eia", "bls"}
PULSE_PROMO_TYPES = {"none", "tpr", "multi-buy", "bogo", "bundle", "app-deal", "loyalty-price", "coupon",
                     "lightning-deal", "other"}
PULSE_PROMO_CONDITIONS = {"app-only", "loyalty-member", "min-quantity", "min-spend", "first-order", "time-window"}
PULSE_EVENT_TYPES = {"retail-event", "competitor-deal", "cost-shock", "policy", "earnings"}
WEEKDAYS = {"mon", "tue", "wed", "thu", "fri", "sat", "sun"}
ISO_WEEK = re.compile(r"^(\d{4})-W(\d{2})$")
PULSE_REQUIRED = ("series_id", "module", "item", "product", "location_id", "channel", "unit", "currency",
                  "source_tier", "collection_mode", "source_route", "source_url", "observe_on", "added", "active",
                  "excluded")


def week_monday(w):
    """ISO week string -> its Monday, or None if not a valid ISO week."""
    m = ISO_WEEK.match(str(w))
    if not m:
        return None
    try:
        return datetime.date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1)
    except ValueError:
        return None


def parse_dt(v):
    if isinstance(v, datetime.datetime):
        return v
    try:
        return datetime.datetime.fromisoformat(str(v))
    except ValueError:
        return None


pulse_series = {}          # series_id -> registry entry
pulse_obs = defaultdict(set)   # series_id -> {week}
pulse_report = {"weeks": [], "latest": None, "observed": 0, "missing2": [], "unavailable3": [], "shrinks": []}
pulse_locations = {l.get("location_id") for l in as_list(data.get("_data/pulse/locations.yml")) if isinstance(l, dict)}
for i, l in enumerate(as_list(data.get("_data/pulse/locations.yml"))):
    where = f"_data/pulse/locations.yml[{i}] {l.get('location_id')}"
    if not SLUG.match(str(l.get("location_id"))):
        err(where, "location_id is not a lowercase slug")
    if l.get("kind") not in ("official-area", "store-area"):
        err(where, "kind must be official-area or store-area")
reg = data.get("_data/pulse/registry.yml")
for i, r in enumerate(as_list(reg)):
    sid = r.get("series_id")
    where = f"_data/pulse/registry.yml[{i}] {sid}"
    for k in PULSE_REQUIRED:
        if r.get(k) is None:
            err(where, f"missing {k}")
    mod, ch = r.get("module"), r.get("channel")
    if mod not in PULSE_MODULES:
        err(where, f"module {mod!r} not in {sorted(PULSE_MODULES)}")
    if ch not in PULSE_CHANNELS:
        err(where, f"channel {ch!r} not in {sorted(PULSE_CHANNELS)}")
    if r.get("collection_mode") not in PULSE_MODES:
        err(where, f"collection_mode {r.get('collection_mode')!r} not in {sorted(PULSE_MODES)}")
    if r.get("source_tier") not in (1, 2, 3):
        err(where, "source_tier must be 1, 2 or 3")
    if r.get("observe_on") not in WEEKDAYS:
        err(where, f"observe_on {r.get('observe_on')!r} not a weekday (mon..sun)")
    if r.get("location_id") not in pulse_locations:
        err(where, f"location_id {r.get('location_id')!r} is not in _data/pulse/locations.yml")
    if week_monday(r.get("added")) is None:
        err(where, f"added {r.get('added')!r} is not an ISO week (YYYY-Www)")
    if mod in PULSE_MODULES and ch in PULSE_CHANNELS and r.get("item"):
        expect = f"{PULSE_MODULES[mod]}-{r['item']}-{r.get('location_id')}-{PULSE_CHANNELS[ch]}"
        if sid != expect:
            err(where, f"series_id should be {expect!r} (module code-item-location-channel code)")
    if not sid or not SLUG.match(str(sid)):
        err(where, "series_id is not a lowercase slug")
    elif sid in pulse_series:
        err(where, "duplicate series_id")
    pulse_series[sid] = r
    if r.get("excluded") and not r.get("exclusion_reason"):
        err(where, "excluded: true needs exclusion_reason")
    if mod == "grocery" and not r.get("reference_size"):
        err(where, "grocery series need reference_size")
    if mod in ("fast-food", "grocery") and not r.get("store_ref"):
        err(where, "fast-food and grocery series need store_ref")
    if r.get("collection_mode") == "script":
        src = r.get("script_source") or {}
        if src.get("provider") not in PULSE_PROVIDERS or not src.get("series"):
            err(where, f"script mode needs script_source with provider in {sorted(PULSE_PROVIDERS)} and a series")
        if ch != "official-series":
            err(where, "script mode is for official series only (AGENTS.md 18)")
    for h in r.get("registry_history") or []:
        if not all(h.get(k) for k in ("date", "field", "reason", "approved_by")):
            err(where, "registry_history entries need date, field, reason and approved_by")

today = datetime.date.today()
history = defaultdict(list)     # series_id -> [(week, entry)]
for path in sorted(glob.glob("_data/pulse/observations/*.yml")):
    name = os.path.basename(path)[:-4]
    monday = week_monday(name)
    if monday is None:
        err(path, "file name must be an ISO week, YYYY-Www.yml")
        continue
    if monday > today:
        err(path, "observation file for a future week")
        continue
    doc = data.get(path) or {}
    if str(doc.get("week")) != name:
        err(path, f"week {doc.get('week')!r} does not match the file name")
    pulse_report["weeks"].append(name)
    seen = set()
    for i, e in enumerate(doc.get("entries") or []):
        sid = e.get("series_id")
        where = f"{path}[{i}] {sid}"
        s = pulse_series.get(sid)
        if s is None:
            err(where, "series_id is not in _data/pulse/registry.yml")
            continue
        if sid in seen:
            err(where, "series observed twice in one week")
        seen.add(sid)
        pulse_obs[sid].add(name)
        history[sid].append((name, e))
        if not s.get("active") or s.get("excluded"):
            err(where, "series is retired or excluded")
        if week_monday(s.get("added")) and monday < week_monday(s["added"]):
            err(where, f"observed before the series was added ({s['added']})")
        t = parse_dt(e.get("observed_at"))
        if t is None or t.tzinfo is None:
            err(where, "observed_at must be an ISO date-time with a UTC offset")
        elif not (monday <= t.date() <= monday + datetime.timedelta(days=6)):
            err(where, f"observed_at {e.get('observed_at')} is outside week {name}")
        if not e.get("source"):
            err(where, "missing source")
        avail = e.get("available")
        if avail not in (True, False):
            err(where, "available must be true or false")
        rp, pp = e.get("regular_price"), e.get("promo_price")
        if avail is True and not _num(rp):
            err(where, "regular_price is required (a number) when available")
        if pp is not None and not _num(pp):
            err(where, "promo_price must be a number or null")
        if _num(rp) and _num(pp) and pp >= rp:
            err(where, "promo_price must be lower than regular_price")
        pt = e.get("promo_type", "none")
        if pt not in PULSE_PROMO_TYPES:
            err(where, f"promo_type {pt!r} not in allowed values")
        if (pp is None) != (pt in ("none", None)):
            err(where, "promo_price and promo_type go together (promo_type: none when there is no promotion)")
        if e.get("promo_condition") is not None and e["promo_condition"] not in PULSE_PROMO_CONDITIONS:
            err(where, f"promo_condition {e['promo_condition']!r} not in allowed values")
        nc = e.get("net_content")
        if s.get("module") == "grocery" and avail and nc is None and not e.get("note"):
            err(where, "grocery entries need net_content, or a note saying the listing did not state it")
        if nc is not None:
            if not isinstance(nc, dict) or not _num(nc.get("value")) or not nc.get("unit"):
                err(where, "net_content must be {value: number, unit: ...}")
            elif e.get("unit_price") is not None:
                base = pp if (pp is not None and e.get("promo_condition") is None) else rp
                if _num(base) and abs(round(base / nc["value"], 3) - e["unit_price"]) > 0.0005:
                    err(where, f"unit_price should be {round(base / nc['value'], 3)} (AGENTS.md 18)")
        if s.get("channel") == "official-series":
            rper = e.get("reference_period")
            if rper is None:
                err(where, "official series need reference_period")
            elif t is not None and str(rper) > t.date().isoformat():
                err(where, "reference_period is after observed_at")

# Reports: coverage of the latest week, gaps, unavailability, shrink events.
weeks = sorted(pulse_report["weeks"])
if weeks:
    latest = weeks[-1]
    pulse_report["latest"] = latest
    due = [sid for sid, s in pulse_series.items() if s.get("active") and not s.get("excluded")
           and week_monday(s.get("added")) and week_monday(s["added"]) <= week_monday(latest)]
    pulse_report["due"] = len(due)
    pulse_report["observed"] = sum(1 for sid in due if latest in pulse_obs[sid])
    if len(weeks) >= 2:
        pulse_report["missing2"] = [sid for sid in due if pulse_series[sid].get("module") != "reference"
                                    and not ({weeks[-1], weeks[-2]} & pulse_obs[sid])]
    for sid, rows in history.items():
        rows.sort(key=lambda x: x[0])
        if len(rows) >= 3 and all(r[1].get("available") is False for r in rows[-3:]):
            pulse_report["unavailable3"].append(sid)
        for (w0, a), (w1, b) in zip(rows, rows[1:]):
            na, nb = a.get("net_content"), b.get("net_content")
            if isinstance(na, dict) and isinstance(nb, dict) and _num(na.get("value")) and _num(nb.get("value")) \
                    and nb["value"] < na["value"] and w1 == latest:
                pulse_report["shrinks"].append(f"{sid} {na['value']}->{nb['value']} {nb.get('unit')}")

events = data.get("_data/pulse/events.yml")
event_ids = set()
for i, ev in enumerate(events if isinstance(events, list) else []):
    where = f"_data/pulse/events.yml[{i}] {ev.get('event_id')}"
    if not SLUG.match(str(ev.get("event_id"))) or ev.get("event_id") in event_ids:
        err(where, "event_id must be a unique lowercase slug")
    event_ids.add(ev.get("event_id"))
    if ev.get("type") not in PULSE_EVENT_TYPES:
        err(where, f"type {ev.get('type')!r} not in {sorted(PULSE_EVENT_TYPES)}")
    if not ev.get("start") or not ev.get("source"):
        err(where, "events need start and source")
    if ev.get("end") and ev.get("start") and str(ev["end"]) < str(ev["start"]):
        err(where, "end is before start")
    for m in ev.get("affects") or []:
        if m not in PULSE_MODULES:
            err(where, f"affects {m!r} is not a module")


class PulseRefs:
    """'YYYY-Www:series_id' (one observation) or 'series_id:YYYY-Www..YYYY-Www' (a range)."""

    def __contains__(self, ref):
        a, _, b = str(ref).partition(":")
        if week_monday(a):
            return a in pulse_obs.get(b, set())
        lo, _, hi = b.partition("..")
        return a in pulse_series and bool(week_monday(lo)) and bool(week_monday(hi)) and lo <= hi


# ---------------------------------------------------------------- 3. briefings
tags = set(data.get("_data/tags.yml") or [])
with open("_config.yml", encoding="utf-8") as fh:
    agents = set((yaml.safe_load(fh) or {}).get("agents", {}).keys())
FNAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-([a-z]+)(?:-[a-z0-9-]+)?\.md$")
for path in sorted(glob.glob("_briefings/*.md")):
    name = os.path.basename(path)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if not text.startswith("---"):
        err(path, "no front matter")
        continue
    try:
        fm = yaml.safe_load(text.split("---", 2)[1]) or {}
    except yaml.YAMLError as exc:
        err(path, f"front matter does not parse: {str(exc).splitlines()[0]}")
        continue
    for k in ("title", "agent", "date", "summary", "tags"):
        if not fm.get(k):
            err(path, f"front matter missing {k}")
    m = FNAME.match(name)
    if not m:
        err(path, "filename is not YYYY-MM-DD-<agent>[-slug].md")
    else:
        if str(fm.get("date")) != m.group(1):
            err(path, f"date {fm.get('date')} does not match filename")
        if fm.get("agent") != m.group(2):
            err(path, f"agent {fm.get('agent')!r} does not match filename")
    if fm.get("agent") and fm["agent"] not in agents:
        err(path, f"agent {fm['agent']!r} not in _config.yml agents")
    t = fm.get("tags") or []
    if not 3 <= len(t) <= 15:
        warn(path, f"{len(t)} tags (expected 3-15)")
    for tag in t:
        if tag not in tags:
            err(path, f"tag {tag!r} not in _data/tags.yml")

# ---------------------------------------------------------------- 4. firm registry
firms = data.get("_data/firms.yml")
firm_report = []
if firms is not None:
    if not isinstance(firms, list):
        err("_data/firms.yml", "must be a list")
        firms = []
    seen = set()
    for f in firms:
        fid = f.get("firm_id")
        where = f"_data/firms.yml {fid}"
        if not fid or not SLUG.match(fid):
            err(where, "firm_id must be a lowercase slug")
        if fid in seen:
            err(where, "duplicate firm_id")
        seen.add(fid)
        for k in ("name", "sector"):
            if not f.get(k):
                err(where, f"missing {k}")
        cids = set(f.get("case_ids") or [])
        aliases = set(f.get("aliases") or [])
        for c in cids:
            if c not in all_case_ids:
                err(where, f"case_id {c!r} not found in any tracker or database file")
        # An entry is one row in an event tracker or the AI pricing change log / subscriptions.
        # Registries (providers.yml) and questions are not entries. The /firms/ page uses the same rule.
        matched, alias_hits = [], defaultdict(int)
        for path, recs in records_by_file.items():
            if os.path.basename(path) in NOT_ENTRIES:
                continue
            for r in recs:
                if not isinstance(r, dict):
                    continue
                by_case = r.get("case_id") in cids or r.get("related_case_id") in cids
                by_alias = False
                for fld in FIRM_FIELDS:
                    if r.get(fld) in aliases:
                        alias_hits[r[fld]] += 1
                        by_alias = True
                if by_alias and r.get("case_id") and r.get("case_id") not in cids:
                    warn(where, f"entry {r.get('case_id')!r} in {os.path.basename(path)} matches an alias "
                                f"but its case_id is not in case_ids (add it if the case is about this firm)")
                if by_case or by_alias:
                    matched.append((path, r))
        for a in aliases:
            if not alias_hits[a]:
                warn(where, f"alias {a!r} matches no entry")
        if len(matched) < 3:
            warn(where, f"only {len(matched)} entries (dossier threshold is 3)")
        dates = sorted(str(r.get("date") or r.get("started") or r.get("announced") or "")
                       for _, r in matched if (r.get("date") or r.get("started") or r.get("announced")))
        n_cases = len({r.get("case_id") for _, r in matched if r.get("case_id")})
        firm_report.append((fid, len(matched), n_cases, dates[0] if dates else None,
                            sorted({os.path.basename(p)[:-4] for p, _ in matched})))

# ---------------------------------------------------------------- 5. questions and claims
question_ids = set()
for i, q in enumerate(as_list(data.get("_data/trackers/questions.yml"))):
    qid = q.get("question_id") if isinstance(q, dict) else None
    if qid is not None:
        if not SLUG.match(str(qid)):
            err(f"_data/trackers/questions.yml[{i}]", f"question_id {qid!r} is not a lowercase slug")
        elif qid in question_ids:
            err(f"_data/trackers/questions.yml[{i}]", f"duplicate question_id {qid!r}")
        question_ids.add(qid)

evidence_ids = {r.get("id") for r in as_list(data.get("_data/trackers/pricing_evidence.yml")) if isinstance(r, dict)}
case_slugs = {os.path.basename(p)[:-3] for p in glob.glob("_cases/*.md")}
briefing_slugs = {os.path.basename(p)[:-3] for p in glob.glob("_briefings/*.md")}
CLAIM_STATUS = {"Open", "Supported", "Contested", "Refuted", "Dead"}
CONFIDENCE = {"High", "Medium", "Low"}
REF_KINDS = {
    "evidence": (evidence_ids, "pricing_evidence.yml id"),
    "tracker": (set(all_case_ids), "case_id in a tracker or database file"),
    "case": (case_slugs, "_cases/ slug"),
    "question": (question_ids, "question_id in questions.yml"),
    "briefing": (briefing_slugs, "_briefings/ file name"),
    "pulse": (PulseRefs(), "YYYY-Www:series_id observed that week, or series_id:YYYY-Www..YYYY-Www"),
}
claims = data.get("_data/claims.yml")
claim_ids = set()
if claims is not None:
    seen = set()
    for c in as_list(claims):
        cid = c.get("claim_id")
        where = f"_data/claims.yml {cid}"
        if not cid or not SLUG.match(cid):
            err(where, "claim_id must be a lowercase slug")
        if cid in seen:
            err(where, "duplicate claim_id")
        seen.add(cid)
        claim_ids.add(cid)
        if not c.get("claim"):
            err(where, "missing claim sentence")
        if c.get("status") not in CLAIM_STATUS:
            err(where, f"status {c.get('status')!r} not in allowed values")
        if c.get("confidence") not in CONFIDENCE:
            err(where, f"confidence {c.get('confidence')!r} not in allowed values")
        if not c.get("agent") or c.get("agent") not in agents:
            err(where, "agent missing or not in _config.yml agents")
        for code in c.get("mechanism_codes") or []:
            if code not in mechanisms:
                err(where, f"mechanism code {code!r} is not in _data/mechanisms.yml")
        pointers = (c.get("evidence_for") or []) + (c.get("evidence_against") or [])
        for ptr in pointers:
            kind, ref = ptr.get("kind"), ptr.get("ref")
            if kind not in REF_KINDS:
                err(where, f"evidence kind {kind!r} not in {sorted(REF_KINDS)}")
            elif str(ref) not in REF_KINDS[kind][0]:
                err(where, f"{kind} ref {ref!r} does not resolve ({REF_KINDS[kind][1]})")
        for q in c.get("related_questions") or []:
            if q not in question_ids:
                err(where, f"related question {q!r} has no matching question_id")
        for d in c.get("related_dives") or []:
            if d not in case_slugs:
                err(where, f"related dive {d!r} not found in _cases/")
        hist = c.get("status_history") or []
        if not hist:
            err(where, "status_history is empty")
        else:
            if hist[0].get("old_status") is not None:
                err(where, "first status_history entry must have old_status: null")
            if hist[-1].get("new_status") != c.get("status"):
                err(where, "status does not match the last status_history entry")
            for h in hist:
                for k in ("date", "new_status", "reason", "proposed_by"):
                    if not h.get(k):
                        err(where, f"status_history entry missing {k}")
                if h.get("confirmed_by") not in (None, "utpal"):
                    err(where, "confirmed_by must be null or 'utpal'")
        if not pointers:
            created = c.get("created")
            try:
                age = (datetime.date.today() - datetime.date.fromisoformat(str(created))).days
            except ValueError:
                age = 0
            if age > 30:
                warn(where, "no evidence after 30 days: move it to questions.yml or mark it Dead")


# ---------------------------------------------------------------- 6. hypotheses
HYP_STATUS = {"Testing", "Deferred", "Graduated", "Dead"}
HUNT_OUTCOME = {"hit", "miss"}
def _testing_cap(default=50):
    """The Testing cap lives in _config.yml (hypothesis_testing_cap) so the pages and the validator agree."""
    try:
        with open("_config.yml", encoding="utf-8") as fh:
            return int((yaml.safe_load(fh) or {}).get("hypothesis_testing_cap", default))
    except (OSError, ValueError, TypeError, yaml.YAMLError):
        return default


TESTING_CAP = _testing_cap()
hyp_report = {"testing": 0, "deferred": 0, "unhunted": [], "review": []}


def as_date(v):
    if isinstance(v, datetime.date):
        return v
    try:
        return datetime.date.fromisoformat(str(v))
    except ValueError:
        return None


# ---------------------------------------------------------------- bibliography
bib = data.get("_data/research/bibliography.yml")
if bib is not None:
    seen_bib = set()
    for b in bib if isinstance(bib, list) else []:
        bid = b.get("bib_id") if isinstance(b, dict) else None
        where = f"_data/research/bibliography.yml {bid}"
        if not bid or not SLUG.match(str(bid)):
            err(where, "bib_id must be a lowercase slug")
        if bid in seen_bib:
            err(where, "duplicate bib_id")
        seen_bib.add(bid)
        if not b.get("citation"):
            err(where, "citation is empty")
        for e in b.get("evidence_ids") or []:
            if e not in evidence_ids:
                err(where, f"evidence id {e!r} does not resolve to pricing_evidence.yml")
        if not b.get("evidence_ids") and not b.get("note"):
            err(where, "an entry with no evidence_ids needs a note saying why")

hyps = data.get("_data/hypotheses.yml")
if hyps is not None:
    if not isinstance(hyps, list):
        err("_data/hypotheses.yml", "must be a list")
        hyps = []
    today = datetime.date.today()
    seen = set()
    for h in hyps:
        if not isinstance(h, dict):
            err("_data/hypotheses.yml", "every entry must be a mapping")
            continue
        hid = h.get("hypothesis_id")
        where = f"_data/hypotheses.yml {hid}"
        if not hid or not SLUG.match(str(hid)):
            err(where, "hypothesis_id must be a lowercase slug")
        if hid in seen:
            err(where, "duplicate hypothesis_id")
        if hid in claim_ids:
            err(where, "hypothesis_id collides with a claim_id (graduation creates a new claim_id)")
        seen.add(hid)
        for k in ("hypothesis", "predicts", "test"):
            if not str(h.get(k) or "").strip():
                err(where, f"{k} is empty (no test, no hypothesis: move it to questions.yml)")
        status = h.get("status")
        if status not in HYP_STATUS:
            err(where, f"status {status!r} not in allowed values")
        if h.get("confidence") not in CONFIDENCE:
            err(where, f"confidence {h.get('confidence')!r} not in allowed values")
        if not h.get("agent") or h.get("agent") not in agents:
            err(where, "agent missing or not in _config.yml agents")
        if not h.get("lanes"):
            err(where, "lanes is empty")
        for ptr in (h.get("evidence_for") or []) + (h.get("evidence_against") or []):
            kind, ref = ptr.get("kind"), ptr.get("ref")
            if kind not in REF_KINDS:
                err(where, f"evidence kind {kind!r} not in {sorted(REF_KINDS)}")
            elif str(ref) not in REF_KINDS[kind][0]:
                err(where, f"{kind} ref {ref!r} does not resolve ({REF_KINDS[kind][1]})")
        rc = h.get("related_claim")
        if rc is not None and rc not in claim_ids:
            err(where, f"related_claim {rc!r} is not a claim_id")
        if status == "Graduated" and not rc:
            err(where, "a Graduated hypothesis must name its related_claim")
        for q in h.get("related_questions") or []:
            if q not in question_ids:
                err(where, f"related question {q!r} has no matching question_id")
        hunts = h.get("hunts") or []
        if h.get("hunt_count") != len(hunts):
            err(where, f"hunt_count {h.get('hunt_count')!r} does not equal the number of hunts ({len(hunts)})")
        hunt_dates = []
        for hu in hunts:
            for k in ("date", "agent", "outcome", "note"):
                if not hu.get(k):
                    err(where, f"hunt entry missing {k}")
            if hu.get("outcome") and hu["outcome"] not in HUNT_OUTCOME:
                err(where, f"hunt outcome {hu['outcome']!r} not in {sorted(HUNT_OUTCOME)}")
            if hu.get("agent") and hu["agent"] not in agents:
                err(where, f"hunt agent {hu['agent']!r} not in _config.yml agents")
            dd = as_date(hu.get("date"))
            if dd:
                hunt_dates.append(dd)
        lh = h.get("last_hunted")
        if lh is not None:
            lhd = as_date(lh)
            if not lhd:
                err(where, f"last_hunted {lh!r} is not an ISO date")
            elif lhd > today:
                err(where, "last_hunted is in the future")
            elif hunt_dates and lhd != max(hunt_dates):
                err(where, "last_hunted does not equal the latest hunt date")
        elif hunts:
            err(where, "hunts are logged but last_hunted is null")
        hist = h.get("history") or []
        if not hist:
            err(where, "history is empty")
        else:
            if hist[0].get("old_status") is not None:
                err(where, "first history entry must have old_status: null")
            if hist[-1].get("new_status") != status:
                err(where, "status does not match the last history entry")
            for e in hist:
                for k in ("date", "new_status", "reason"):
                    if not e.get(k):
                        err(where, f"history entry missing {k}")
        if status == "Deferred":
            hyp_report["deferred"] += 1
            if not str(h.get("reopen_when") or "").strip():
                err(where, "a Deferred hypothesis must say in reopen_when what would reopen the hunt")
        if status == "Testing":
            hyp_report["testing"] += 1
            hyp_report["unhunted"].append((str(lh) if lh else "never", hid))
            has_evidence = bool(h.get("evidence_for") or h.get("evidence_against"))
            misses = [hu for hu in hunts if hu.get("outcome") == "miss"]
            if len(hunts) >= 3 and not has_evidence:
                hyp_report["review"].append(hid)
                warn(where, f"{len(hunts)} hunts and no evidence: review (keep hunting with a reason, or mark Dead)")
    hyp_ids = {h.get("hypothesis_id") for h in hyps if isinstance(h, dict)}
    for h in hyps:
        if isinstance(h, dict) and h.get("from_claim") and h["from_claim"] not in claim_ids:
            err(f"_data/hypotheses.yml {h.get('hypothesis_id')}", f"from_claim {h['from_claim']!r} is not a claim_id")
    for c in claims or []:
        sb = c.get("superseded_by") if isinstance(c, dict) else None
        if sb and sb not in hyp_ids:
            err(f"_data/claims.yml {c.get('claim_id')}", f"superseded_by {sb!r} is not a hypothesis_id")
        if sb and c.get("status") != "Dead":
            err(f"_data/claims.yml {c.get('claim_id')}", "a claim superseded by a hypothesis must be Dead")
    if hyp_report["testing"] > TESTING_CAP:
        err("_data/hypotheses.yml", f"{hyp_report['testing']} hypotheses in Testing (cap is {TESTING_CAP})")

# ---------------------------------------------------------------- 8. earnings pricing watch (AGENTS.md section 15)
EARN_VOCAB = {
    "price_signal": {"raising", "holding", "cutting", "mixed", "not-discussed"},
    "elasticity_signal": {"none-seen", "some", "significant", "not-discussed"},
    "promo_signal": {"increasing", "stable", "decreasing", "not-discussed"},
    "metric_family": {"price-only", "price-mix", "ticket", "per-customer", "unit-revenue", "take-rate",
                      "commodity-realized", "rate-change", "none"},
    "explanation_category": set(VOCAB["_data/trackers/explanations.yml"]["category"]),
}
HIDDEN_SIGNALS = {"pack-size", "pack-price-architecture", "fees", "surcharge", "unbundling", "membership", "credits",
                  "personalized-pricing", "dynamic-pricing", "tariff-pass-through", "price-lock"}
SOURCE_TYPES = {"transcript", "prepared-remarks", "press-release", "filing", "presentation"}
companies = data.get("_data/earnings/companies.yml")
tickers = set()
if companies is not None:
    for i, c in enumerate(companies if isinstance(companies, list) else []):
        where = f"_data/earnings/companies.yml[{i}] {c.get('ticker')}"
        for k in ("company", "ticker", "country", "sector", "tier", "metric", "why"):
            if c.get(k) in (None, ""):
                err(where, f"missing {k}")
        if str(c.get("ticker")) in tickers:
            err(where, "duplicate ticker")
        tickers.add(str(c.get("ticker")))
        if c.get("tier") not in (1, 2):
            err(where, "tier must be 1 or 2")
        if c.get("firm_id") and c["firm_id"] not in {f.get("firm_id") for f in (firms or [])}:
            err(where, f"firm_id {c['firm_id']!r} not in _data/firms.yml")
seen_earn = set()
for i, r in enumerate(as_list(data.get("_data/trackers/earnings_pricing.yml"))):
    if not isinstance(r, dict):
        continue
    where = f"_data/trackers/earnings_pricing.yml[{i}] {r.get('id')}"
    rid = r.get("id")
    if not rid or not SLUG.match(str(rid)):
        err(where, "id must be a lowercase slug")
    if rid in seen_earn:
        err(where, "duplicate id")
    seen_earn.add(rid)
    if str(r.get("ticker")) not in tickers:
        err(where, f"ticker {r.get('ticker')!r} is not in _data/earnings/companies.yml")
    for k in ("company", "period", "call_date", "price_signal", "metric_family", "sources", "agent"):
        if r.get(k) in (None, "", []):
            err(where, f"missing {k}")
    for k, allowed in EARN_VOCAB.items():
        if r.get(k) is not None and r[k] not in allowed:
            err(where, f"{k}={r[k]!r} not in allowed values")
    for h in r.get("hidden_signals") or []:
        if h not in HIDDEN_SIGNALS:
            err(where, f"hidden_signal {h!r} not in allowed values")
    for k in ("price_effect_pct", "volume_effect_pct", "organic_growth_pct", "pricing_questions"):
        if r.get(k) is not None and not _num(r[k]):
            err(where, f"{k} must be a number or null")
    if r.get("metric_family") == "none" and r.get("price_effect_pct") is not None:
        err(where, "metric_family none cannot carry a price_effect_pct")
    for src in r.get("sources") or []:
        if not isinstance(src, dict) or src.get("type") not in SOURCE_TYPES or not src.get("url"):
            err(where, f"each source needs type in {sorted(SOURCE_TYPES)} and a url")
    if r.get("quote") and len(str(r["quote"]).split()) > 20:
        err(where, "quote is longer than 20 words")

# ---------------------------------------------------------------- 9. Pricing Conundrum archive (AGENTS.md section 16)
PUB_KINDS = {"essay", "case-study", "teaching-case", "teaching-note", "concept", "book-excerpt", "talk", "publication-note"}
published = data.get("_data/substack/published.yml")
if published is not None:
    slugs = {r.get("slug") for r in published if isinstance(r, dict)}
    for i, r in enumerate(published if isinstance(published, list) else []):
        where = f"_data/substack/published.yml[{i}] {r.get('slug')}"
        for k in ("slug", "title", "date", "url", "audience", "kind", "themes", "file"):
            if not r.get(k):
                err(where, f"missing {k}")
        if r.get("audience") not in ("free", "paid"):
            err(where, "audience must be free or paid")
        if r.get("kind") not in PUB_KINDS:
            err(where, f"kind {r.get('kind')!r} not in {sorted(PUB_KINDS)}")
        if r.get("file") and not os.path.exists(r["file"]):
            err(where, f"file {r['file']} does not exist")
        if r.get("version_of") and r["version_of"] not in slugs:
            err(where, f"version_of {r['version_of']!r} is not a catalogued slug")
        for c in r.get("related_claims") or []:
            if c not in claim_ids:
                err(where, f"related_claims {c!r} is not a claim_id")
        for c in r.get("related_ideas") or []:
            if c not in {x.get("idea_slug") for x in as_list(data.get("_data/substack/ideas.yml")) if isinstance(x, dict)}:
                err(where, f"related_ideas {c!r} is not an idea_slug")


# ---------------------------------------------------------------- 6b. paper notes (AGENTS.md section 19, Spec J)
POINTER_ROLES = {"Direct test", "Partial test", "Boundary", "Context"}
PAPER_VOCAB = {
    "repository": {"ssrn", "arxiv", "nber", "journal", "author-site", "institutional-repository", "conference",
                   "regulator", "research-institute", "other"},
    "paper_status": {"working-paper", "accepted", "published", "withdrawn", "retracted"},
    "stakes": {"hypothetical", "incentivized", "real-transactions", "model", "mixed"},
    "preregistered": {"yes", "partial", "no", "not-stated", "not-applicable"},
    "data_code": {"public", "on-request", "withheld-in-review", "none", "not-checked"},
    "funding_conflicts": {"disclosed", "none-disclosed", "not-checked"},
    "selection_tier": {"A", "B", "C"},
    "note_status": {"draft", "checked", "published"},
}
PAPER_LISTS = {
    "design": {"lab-experiment", "online-experiment", "field-experiment", "natural-experiment", "audit",
               "observational", "survey", "qualitative", "structural-model", "computational-simulation",
               "theory", "review", "meta-analysis"},
    "outcome_type": {"observed-behaviour", "incentivized-choice", "stated-intention", "stated-attitude-or-belief",
                     "market-data", "model-output"},
}
TEXT_ROUTES = {"repository-download", "uploaded", "author-site", "open-access-journal"}
PROPOSAL_KINDS = {"evidence-rows", "bibliography", "tracker-update", "new-question", "claim-pointer", "claim-verdict",
                  "claim-new", "hypothesis-graduation", "hypothesis-status", "hypothesis-new", "testing-slot"}
PROPOSAL_ACTIONS = {"routine", "decision"}
PROPOSAL_STATUS = {"waiting", "accepted", "declined", "done"}
CHECK_RESULTS = {"all-match", "fixed", "open-mismatches"}
PAPER_HEADINGS = ["In brief", "What they did", "What they found", "Evidence mapping", "Limits",
                  "How it connects", "Proposals", "Version log"]
CANDIDATE_STATUS = {"candidate", "waiting-text", "selected", "declined", "expired", "noted"}
CANDIDATE_BY = {"claude", "chatgpt", "meta", "utpal"}
CANDIDATE_TOUCH = {"claim", "hypothesis", "question", "tracker"}

bib_by_id = {b.get("bib_id"): b for b in as_list(data.get("_data/research/bibliography.yml")) if isinstance(b, dict)}
hyp_ids = {h.get("hypothesis_id") for h in as_list(data.get("_data/hypotheses.yml")) if isinstance(h, dict)}
paper_report = {"recheck": [], "waiting_text": [], "decisions": [], "drafts": []}
paper_proposal_refs = set()


def norm_title(t):
    return re.sub(r"[^a-z0-9]+", " ", str(t or "").lower()).strip()


candidates = data.get("_data/research/paper_candidates.yml")
candidate_ids = set()
if candidates is not None:
    seen_doi, seen_title = set(), set()
    for i, c in enumerate(as_list(candidates)):
        if not isinstance(c, dict):
            err("_data/research/paper_candidates.yml", f"entry {i} is not a mapping")
            continue
        cid = c.get("candidate_id")
        where = f"_data/research/paper_candidates.yml {cid}"
        if not cid or not SLUG.match(str(cid)):
            err(where, "candidate_id must be a lowercase slug")
        if cid in candidate_ids:
            err(where, "duplicate candidate_id")
        candidate_ids.add(cid)
        for k in ("title", "url", "access_route", "reason", "proposed_on", "expires_on"):
            if not c.get(k):
                err(where, f"missing {k}")
        if c.get("status") not in CANDIDATE_STATUS:
            err(where, f"status {c.get('status')!r} not in {sorted(CANDIDATE_STATUS)}")
        if c.get("tier") not in PAPER_VOCAB["selection_tier"]:
            err(where, f"tier {c.get('tier')!r} not in A / B / C")
        if c.get("proposed_by") not in CANDIDATE_BY:
            err(where, f"proposed_by {c.get('proposed_by')!r} not in {sorted(CANDIDATE_BY)}")
        for t in c.get("touches") or []:
            kind, ref = t.get("kind"), t.get("ref")
            ok = {"claim": claim_ids, "hypothesis": hyp_ids, "question": question_ids,
                  "tracker": set(all_case_ids)}.get(kind)
            if ok is None:
                err(where, f"touches kind {kind!r} not in {sorted(CANDIDATE_TOUCH)}")
            elif ref not in ok:
                err(where, f"touches {kind} {ref!r} does not resolve")
        doi = str(c.get("doi") or "").lower().strip()
        if doi:
            if doi in seen_doi:
                err(where, f"duplicate DOI {doi}")
            seen_doi.add(doi)
        nt = norm_title(c.get("title"))
        if nt in seen_title:
            err(where, "duplicate title (normalised)")
        seen_title.add(nt)
        if c.get("status") == "waiting-text":
            paper_report["waiting_text"].append(cid)


def row_matches(file_rows, case_id, row):
    rows = [r for r in file_rows if isinstance(r, dict) and r.get("case_id") == case_id]
    if not rows:
        return "no row with that case_id"
    if row is None:
        return None if len(rows) == 1 else f"{len(rows)} rows share this case_id: name the row"
    for r in rows:
        if any(str(v) == str(row) for v in r.values() if isinstance(v, (str, int, datetime.date))):
            return None
    return f"no {case_id} row matches {row!r}"


# ---- technical notes (AGENTS.md section 21) ----
for path in sorted(glob.glob("_technical_notes/*.md")):
    slug = os.path.basename(path)[:-3]
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    parts = text.split("---", 2)
    if not text.startswith("---") or len(parts) < 3:
        err(path, "no front matter")
        continue
    try:
        fm = yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError as exc:
        err(path, f"front matter does not parse: {str(exc).splitlines()[0]}")
        continue
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        err(path, "file name must be a lowercase slug with hyphens")
    for k in ("title", "author", "date", "summary"):
        if not fm.get(k):
            err(path, f"{k} is missing")
    for c in fm.get("companion_posts") or []:
        if not (isinstance(c, dict) and c.get("title") and c.get("url")):
            err(path, "each companion_posts entry needs title and url")
    folder = f"assets/technical-notes/{slug}"
    if os.path.isdir(folder) and not os.path.isfile(f"{folder}/README.txt"):
        err(path, f"{folder}/ needs a README.txt")

today = datetime.date.today()
for path in sorted(glob.glob("_papers/*.md")):
    name = os.path.basename(path)[:-3]
    if name == "TEMPLATE":
        continue
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    parts = text.split("---", 2)
    if not text.startswith("---") or len(parts) < 3:
        err(path, "no front matter")
        continue
    try:
        fm = yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError as exc:
        err(path, f"front matter does not parse: {str(exc).splitlines()[0]}")
        continue
    body = parts[2]
    bid = fm.get("bib_id")
    status = fm.get("note_status")
    if bid != name:
        err(path, f"file name must equal bib_id ({bid!r})")
    if bid not in bib_by_id:
        if status in ("checked", "published"):
            err(path, f"bib_id {bid!r} not in bibliography.yml (required once the note is checked)")
        elif bid not in candidate_ids:
            err(path, f"bib_id {bid!r} is in neither bibliography.yml nor paper_candidates.yml")
    for k, allowed in PAPER_VOCAB.items():
        if fm.get(k) not in allowed:
            err(path, f"{k} {fm.get(k)!r} not in {sorted(allowed)}")
    for k, allowed in PAPER_LISTS.items():
        v = fm.get(k)
        if not isinstance(v, list) or not v:
            err(path, f"{k} must be a non-empty list")
        else:
            for x in v:
                if x not in allowed:
                    err(path, f"{k} value {x!r} not in {sorted(allowed)}")
    if fm.get("text_read") != "full":
        err(path, "text_read must be full: notes are written from the full text only")
    if fm.get("written_by") not in agents:
        err(path, "written_by missing or not in _config.yml agents")
    t = fm.get("tags") or []
    if not t:
        err(path, "tags are required")
    for tag in t:
        if tag not in tags:
            err(path, f"tag {tag!r} not in _data/tags.yml")
    for code in fm.get("mechanism_codes") or []:
        if code not in mechanisms:
            err(path, f"mechanism code {code!r} is not in _data/mechanisms.yml")
    vers = fm.get("versions") or []
    if not vers:
        err(path, "versions is empty")
    for v in vers:
        for k in ("version_date", "read_on", "text_route", "change"):
            if not v.get(k):
                err(path, f"version entry missing {k}")
        if v.get("text_route") not in TEXT_ROUTES:
            err(path, f"text_route {v.get('text_route')!r} not in {sorted(TEXT_ROUTES)}")
        if v.get("text_route") == "uploaded" and not v.get("file_sha256"):
            err(path, "an uploaded PDF needs file_sha256")
    rc = as_date(fm.get("recheck_after"))
    if fm.get("paper_status") in ("working-paper", "accepted") and rc is None:
        err(path, "working papers need recheck_after")
    if rc and rc <= today:
        paper_report["recheck"].append(f"{bid} (due {rc})")
    # body headings, in order
    heads = re.findall(r"^## (.+?)\s*$", body, flags=re.M)
    if heads != PAPER_HEADINGS:
        err(path, f"body headings must be exactly {PAPER_HEADINGS}; found {heads}")
    # links
    links = fm.get("links") or {}
    if not fm.get("links_checked_on"):
        err(path, "links_checked_on is missing")
    for kind, ids in (("claims", claim_ids), ("hypotheses", hyp_ids)):
        for l in links.get(kind) or []:
            if l.get("ref") not in ids:
                err(path, f"{kind} link {l.get('ref')!r} does not resolve")
            if l.get("role") not in POINTER_ROLES:
                err(path, f"{kind} link {l.get('ref')!r}: role {l.get('role')!r} not in {sorted(POINTER_ROLES)}")
    for l in links.get("questions") or []:
        if l.get("ref") not in question_ids:
            err(path, f"question link {l.get('ref')!r} does not resolve")
    for l in links.get("trackers") or []:
        f = f"_data/trackers/{l.get('file')}.yml"
        if f not in data:
            err(path, f"tracker link file {l.get('file')!r} not found in _data/trackers/")
            continue
        problem = row_matches(as_list(data[f]), l.get("case_id"), l.get("row"))
        if problem:
            err(path, f"tracker link {l.get('file')}:{l.get('case_id')}: {problem}")
    for b in links.get("related_bib") or []:
        if b not in bib_by_id:
            err(path, f"related_bib {b!r} not in bibliography.yml")
    # proposals
    seen_p = set()
    for pr in fm.get("proposals") or []:
        pid = pr.get("id")
        if not pid or not SLUG.match(str(pid)):
            err(path, f"proposal id {pid!r} must be a lowercase slug")
        if pid in seen_p:
            err(path, f"duplicate proposal id {pid!r}")
        seen_p.add(pid)
        if pr.get("kind") not in PROPOSAL_KINDS:
            err(path, f"proposal {pid}: kind {pr.get('kind')!r} not in allowed values")
        if pr.get("action") not in PROPOSAL_ACTIONS:
            err(path, f"proposal {pid}: action must be routine or decision")
        if pr.get("status") not in PROPOSAL_STATUS:
            err(path, f"proposal {pid}: status {pr.get('status')!r} not in {sorted(PROPOSAL_STATUS)}")
        if pr.get("status") in ("accepted", "declined") and not pr.get("decided_on"):
            err(path, f"proposal {pid}: decided_on is required once accepted or declined")
        if not pr.get("ref"):
            err(path, f"proposal {pid}: ref is missing")
        opts = pr.get("options")
        if opts is not None:
            if not isinstance(opts, list) or not all(isinstance(o, str) and o and "|" not in o for o in opts):
                err(path, f"proposal {pid}: options must be a list of non-empty strings without '|'")
            elif pr.get("action") != "decision":
                err(path, f"proposal {pid}: only decision proposals take options")
            else:
                if pr.get("recommended") is not None and pr.get("recommended") not in opts:
                    err(path, f"proposal {pid}: recommended {pr.get('recommended')!r} is not one of its options")
                for o in pr.get("options_need_note") or []:
                    if o not in opts:
                        err(path, f"proposal {pid}: options_need_note {o!r} is not one of its options")
        paper_proposal_refs.add(f"{bid}#{pid}")
        if pr.get("action") == "decision" and pr.get("status") == "waiting":
            paper_report["decisions"].append(f"{bid}#{pid}")
    # check and publication
    chk = fm.get("check") or {}
    if chk.get("result") is not None and chk.get("result") not in CHECK_RESULTS:
        err(path, f"check result {chk.get('result')!r} not in {sorted(CHECK_RESULTS)}")
    if status in ("checked", "published"):
        for k in ("by", "checked_on", "version_checked", "result"):
            if not chk.get(k):
                err(path, f"a {status} note needs check.{k}")
        if chk.get("result") == "open-mismatches":
            err(path, "a note with open mismatches cannot be checked or published")
        if chk.get("by") == fm.get("written_by") and "session" not in str(chk.get("by")):
            warn(path, "check.by equals written_by: name the separate session that checked it")
    if fm.get("published") is not False and status not in ("checked", "published"):
        err(path, "a draft note must carry published: false")
    if status == "draft":
        paper_report["drafts"].append(bid)
    # evidence mapping against the bibliography (once checked)
    if status in ("checked", "published") and bid in bib_by_id:
        m = re.search(r"^## Evidence mapping\s*$(.*?)^## ", body, flags=re.M | re.S)
        mapped = set(re.findall(r"^\|\s*`([a-z0-9-]+)`", m.group(1), flags=re.M)) if m else set()
        listed = set(bib_by_id[bid].get("evidence_ids") or [])
        if mapped != listed:
            err(path, f"evidence mapping lists {sorted(mapped)} but bibliography lists {sorted(listed)}")

# ---------------------------------------------------------------- 7. decisions (AGENTS.md section 14)
DECISION_KINDS = {
    "claim": claim_ids,
    "question": question_ids,
    "idea": {i.get("idea_slug") for i in as_list(data.get("_data/substack/ideas.yml")) if isinstance(i, dict)},
    "dive": case_slugs,
    "hypothesis": {h.get("hypothesis_id") for h in (hyps or []) if isinstance(h, dict)},
    "paper": paper_proposal_refs,
}
RECOMMENDATIONS = {"Confirm", "Change", "Approve", "Revise", "Promote", "Start", "Park", "Kill", "Keep",
                   "Mark in progress", "Dead end", "Open slot", "Defer", "Accept", "Decline"}
decisions = data.get("_data/decisions.yml")
if decisions is not None:
    open_refs = set()
    for i, d in enumerate(decisions if isinstance(decisions, list) else []):
        where = f"_data/decisions.yml[{i}] {d.get('kind')}:{d.get('ref')}"
        kind = d.get("kind")
        if kind not in DECISION_KINDS:
            err(where, f"kind {kind!r} not in {sorted(DECISION_KINDS)}")
        elif d.get("ref") not in DECISION_KINDS[kind]:
            err(where, f"ref {d.get('ref')!r} does not resolve")
        if d.get("recommendation") not in RECOMMENDATIONS and not (d.get("recommendation") is None and d.get("decided")):
            err(where, f"recommendation {d.get('recommendation')!r} not in allowed values (null only for a decided item)")
        for k in ("note", "date", "agent"):
            if not d.get(k):
                err(where, f"missing {k}")
        if (d.get("decided") is None) != (d.get("decision") is None):
            err(where, "decided and decision are set together")
        if d.get("decided") is None:
            key = (kind, d.get("ref"))
            if key in open_refs:
                err(where, "two open recommendations for the same item")
            open_refs.add(key)

# ---------------------------------------------------------------- output
if "--gaps" in sys.argv:
    print(f"Raw figures: {len(raw_report['computable'])} entries can have magnitude_pct computed now; "
          f"{len(raw_report['missing'])} entries in {', '.join(RAW_TRACKERS)} have neither raw figures nor magnitude_pct")
    for w, e in raw_report["computable"]:
        print("   computable:", w, "->", e)
if "--firms" in sys.argv:
    print("Firm registry report (firm_id, entries, cases, first_seen, files):")
    for row in sorted(firm_report, key=lambda x: -x[1]):
        print("  ", *row)
if "--hypotheses" in sys.argv and hyps is not None:
    print(f"Hypotheses: {hyp_report['testing']} of {TESTING_CAP} Testing slots in use; {hyp_report['deferred']} Deferred")
    order = sorted(hyp_report["unhunted"], key=lambda x: (x[0] != "never", x[0]))
    print("  longest unhunted:", ", ".join(f"{hid} ({d})" for d, hid in order[:5]) or "none")
    print("  due a 3-hunt review:", ", ".join(hyp_report["review"]) or "none")
if "--pulse" in sys.argv:
    if pulse_report["latest"]:
        print(f"Price pulse: week {pulse_report['latest']}, {pulse_report['observed']} of {pulse_report['due']} "
              f"active series observed; {len(pulse_series)} series registered")
    else:
        print(f"Price pulse: no observations yet; {len(pulse_series)} series registered")
    print("  missing two weeks running:", ", ".join(pulse_report["missing2"]) or "none")
    print("  unavailable three weeks running:", ", ".join(pulse_report["unavailable3"]) or "none")
    print("  shrink events this week:", ", ".join(pulse_report["shrinks"]) or "none")
if "--papers" in sys.argv:
    print(f"Paper notes: {len(glob.glob('_papers/*.md')) - 1} notes; drafts awaiting the independent check: "
          f"{', '.join(paper_report['drafts']) or 'none'}")
    print("  rechecks due:", ", ".join(paper_report["recheck"]) or "none")
    print("  candidates waiting for full text:", ", ".join(paper_report["waiting_text"]) or "none")
    print("  proposals waiting on Utpal:", ", ".join(paper_report["decisions"]) or "none")
for w in warnings:
    print("WARNING", w)
for e in errors:
    print("ERROR", e)
print(f"{len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
