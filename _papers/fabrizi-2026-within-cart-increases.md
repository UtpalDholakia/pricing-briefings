---
bib_id: fabrizi-2026-within-cart-increases
published: true
repository: ssrn
repository_id: '7508619'
paper_status: working-paper
versions:
- version_date: '2026-09-26'
  repository_version: null
  pages: 47
  file_sha256: 'b4f8c336e94192f68858e9d5ec411c485b2d07d9bca7621822e302fc58566809'
  read_on: '2026-12-10'
  text_route: uploaded
  materials_missing: []
  change: first version read (SSRN, last revised 2026-09-26; 32-page paper plus 15-page online appendix)
text_read: full
design: [field-experiment]
outcome_type: [observed-behaviour]
stakes: real-transactions
total_analysed_n: 21242
population: 'New and recurring customers of 1000Farmacie, an Italian online pharmacy marketplace, whose carts produced a within-cart price increase below €10'
country: [it]
preregistered: not-stated
data_code: none
funding_conflicts: none-disclosed
selection_tier: A
links_checked_on: '2026-12-10'
links:
  claims:
  - {ref: tolerance-is-learned, role: Boundary, note: 'Recurring customers who had earlier completed a purchase through this platform''s own cart rises lost less conversion when a new rise was passed on. The current rise is randomized; past exposure is not, so familiarity and selection cannot be separated (p = .049). Adaptation to one explained platform mechanism, not to price rises in general or across an inflation episode.'}
  hypotheses:
  - {ref: silent-rise-backlash, role: Boundary, note: 'Compares a visible rise with no rise at all, not a silent with an announced rise. A suggestive decomposition (appendix B.6, under an untestable assumption) attributes most of the conversion loss to seeing a displayed price revised upward rather than to the higher price itself, among rises up to 7.4% of cart value.'}
  - {ref: fee-timing-fairness-boundary, role: Boundary, note: 'The revised item is the product price, not a fee, and fairness is not measured; the paper itself distinguishes its setting from drip pricing.'}
  - {ref: menu-threshold-is-fairness, role: Context, note: 'No detected conversion effect for rises below €1 (bins are in euros; €1 is about 2.7% of the median cart, below the hypothesis''s roughly 5%), larger losses above; neither detection nor fairness is measured.'}
  questions:
  - {ref: partitioning-drip-boundary-2026, note: 'A third case beside fee partitioning and drip pricing: a product''s own displayed price revised upward after selection.'}
  - {ref: menu-price-threshold-jnd-or-fairness-2026, note: 'Field evidence of a range of small rises with no detected effect, without measuring detection or fairness.'}
  trackers: []
  related_bib: [santana-dallas-morwitz-2020, blake-et-al-2021, zhang-et-al-2020, morwitz-greenleaf-johnson-1998]
mechanism_codes: [reference-price, price-change-communication, transaction-utility]
tags: ["Academic research", "price increases", "Platform pricing", "retailing", "Pricing Psychology"]
proposals:
- {id: bibliography, kind: bibliography, ref: _data/research/bibliography.yml, action: routine, status: done, decided_on: null}
- {id: evidence-rows, kind: evidence-rows, ref: _data/trackers/pricing_evidence.yml, action: routine, status: done, decided_on: null}
- {id: claim-pointer-tolerance, kind: claim-pointer, ref: tolerance-is-learned, action: routine, status: done, decided_on: null}
- {id: pointer-silent-rise, kind: claim-pointer, ref: silent-rise-backlash, action: routine, status: done, decided_on: null}
- {id: pointer-fee-timing, kind: claim-pointer, ref: fee-timing-fairness-boundary, action: routine, status: done, decided_on: null}
- {id: pointer-menu-threshold, kind: claim-pointer, ref: menu-threshold-is-fairness, action: routine, status: done, decided_on: null}
note_status: checked
written_by: claude
written_on: '2026-12-10'
check:
  by: 'separate Claude session (independent checker, given only the check packet)'
  checked_on: '2026-12-10'
  version_checked: '2026-09-26'
  result: fixed
  corrections:
  - {item: total_analysed_n, was: '21,573 (randomized)', now: '21,242 (analysed; Exp 3 uses 7,471 of 7,802)', page: 28}
  - {item: 'tolerance-is-learned role', was: 'Partial test, called first experimental evidence on adaptation', now: 'Boundary; exposure not randomized, consistent with rather than supports', page: 23}
  - {item: 'Santana et al. comparison', was: 'shoppers mostly did not keep their choice', now: 'design contrast; authors read removal-then-abandon as consistent with a possible role for search costs', page: 21}
  - {item: 'silent-rise-backlash link', was: 'consistent with the hypothesis direction', now: 'loosely related; 7.4% scope; benchmark closer to upfront pricing', page: '38-40'}
  - {item: preregistered, was: "'no'", now: 'not-stated (new value)', page: null}
  - {item: 'mechanism fields in rows', was: 'stated as fact', now: 'framed as the authors'' interpretation or untested', page: '2, 14-16, 21, 23'}
  - {item: 'added limits and numbers', was: null, now: 'single-product scope; off-policy evaluation, carts up to €100, 3 of 5 folds; K15 sensitivity (upper CI bound), K17 expanded, K18 objective, K19 cart splitting; SEs in pp', page: '21, 25-30, 40, 47'}
recheck_after: '2027-06-10'
---

## In brief

On 1000Farmacie, an Italian online pharmacy marketplace, each cart goes
to the single pharmacy with the lowest total price, which can raise an
item's price above the price the shopper saw while browsing. In three
randomized field experiments, the platform either passed such a rise on
to the shopper or absorbed it. Passing it on cut new customers'
purchases within 48 hours from 45.9% to 35.9% and lowered purchasing
over the next 90 days. Losses grew with the size of the rise, and at
larger rises were bigger for low-value carts. Recurring customers who
had earlier completed a purchase despite such a rise reacted less.
These are real purchases, but the exposure comparison for recurring
customers is not randomized, and the paper reports no preregistration.

## What they did

- **Setting.** More than 70 pharmacies sell over-the-counter health
  products; the site shows each product's lowest price across them. When
  a cart is assigned to one pharmacy, some items can cost more than
  their browsing price. About 75% of customers who view a multi-item cart
  meet at least one such rise; the median first rise is €3 on a €40
  cart. Under pass-through the higher price is shown with an information
  icon explaining the change; under absorption the browsing price is kept
  and the platform pays the difference. Customers whose rise at the
  first cart view was €10 or more (0.23% of otherwise eligible
  customers) were not enrolled.
- **Experiment 1 (new customers; Feb 13–24, 2026).** 11,995 customers
  randomized at their first eligible cart view: 6,030 pass-through,
  5,965 absorption. Outcomes: purchase within 48 hours, spending,
  clickstream actions, and purchasing over the next 90 days.
- **Experiment 2 (recurring customers; Nov 11–17, 2025).** 1,776
  customers with a purchase in the previous three months: 900
  pass-through, 876 absorption. Purchase histories show whether each had
  earlier completed a purchase involving a within-cart rise.
- **Experiment 3 (new customers; Mar 3–13, 2026).** 7,802 customers
  (7,471 with carts up to €100, the sample analysed), used only to test
  the absorption policy out of sample. The policy is estimated on the
  11,503 Experiment 1 customers with carts up to €100.
- Assignment held for seven days or until checkout. The paper says
  nothing about preregistration either way. Heterogeneity analyses use pre-treatment cart
  features, so they describe how the effect varies, not the effect of
  changing those features.

## What they found

PDF pages are given. The main text's printed page numbers match the PDF
(pp. 1–32); the online appendix restarts its numbering, so appendix page
1 is PDF page 33.

| # | Study | Comparison | Values (n per arm) | Test | Status | Page |
|---|---|---|---|---|---|---|
| K1 | Exp 1 | Purchase within 48 h: pass-through vs absorption | 35.92% (6,030) vs 45.90% (5,965); raw difference −9.98 pp | regression −9.95 pp (SE 0.89 pp), p < .001; −21.67% | Main outcome | 12 |
| K2 | Exp 1 | Spending per assigned customer | €18.98 vs €22.41 | −€3.38 (SE 0.57), p < .001; −15.09% | Main outcome | 12–13 |
| K3 | Exp 1 | Spending among purchasers (descriptive, selected) | €52.84 vs €48.82 | — | Descriptive | 13 |
| K4 | Exp 1 | Robustness: 24-hour and 7-day windows; logit | −9.73 pp; −10.27 pp; logit −0.4139 | all p < .001 | Robustness | 33 |
| K5 | Exp 1 | Purchase effect by rise size (five bins, € range) | [0.10, 1.00) −1.25 pp; [1.00, 2.10) −6.84; [2.10, 3.60) −10.42; [3.60, 5.70) −14.32; [5.70, 9.90] −16.78 (bin N 2,354 to 2,456) | lowest bin p = .541; others p < .001 | Heterogeneity | 14 |
| K6 | Exp 1 | Rise size × cart value (median €36.55) | at the mean rise of €3.38, loss 6.02 pp smaller for higher-value carts; slope difference 1.53 pp per € | joint F = 8.66, p < .001; level p = .016; slope p = .074 | Heterogeneity | 16 |
| K7 | Exp 1 | Cumulative abandonment gap over time | immediate 0.72 pp; 1 min 4.37; 5 min 8.26 (about 83% of the 48-h gap) | immediate p = .271; later p < .001 | Process | 18–19 |
| K8 | Exp 1 | First action after the cart view | removal +8.49 pp (+44.44%); removing an affected item +7.79 pp (+63.13%); unaffected item +0.70 pp | p < .001; p < .001; p = .134 | Process | 19 |
| K9 | Exp 1 | Remove first, then abandon | +8.02 pp (+71.21%; about 81% of the gap) | p < .001 | Process | 20 |
| K10 | Exp 1 | 90-day follow-up | any purchase −2.12 pp (SE 0.70 pp) on a 19.11% baseline (−11.09%); purchases −0.0406; spending −€1.95 | p = .003; p = .014; p = .068 | Secondary | 22 |
| K11 | Exp 1 | Shorter follow-up windows | any purchase: 30 days −0.85 pp (n.s.); 60 days −1.54 pp | 30 d p ≥ .10; 60 d p < .05 | Secondary | 44 |
| K12 | Exp 2 | Purchase within 48 h, recurring customers | −7.34 pp (SE 2.22 pp) on a 70.89% baseline (−10.35%); 900 vs 876 | p < .001 | Main outcome | 23–24 |
| K13 | Exp 2 | Effect × earlier purchase with a within-cart rise (73% of customers had one) | pass-through effect 10.44 pp less negative (SE 5.31 pp); purchase-count interaction +0.57 pp | p = .049; p = .488 | Heterogeneity, not randomized | 23–24, 44 |
| K14 | Exp 2 | Robustness of K13 | +11.30 pp (heavy buyers excluded, p < .05); +10.63 pp (12-month history, p < .10); +10.50 pp (repeat-buyer indicator, p < .10) | — | Robustness | 45 |
| K15 | Exp 1 | Decomposition, rises up to 7.4% of cart value (2,943 absorption, 3,011 pass-through) | total −5.04 pp [90% CI −7.15, −2.93]; price level −0.58 [−0.66, −0.50]; revision −4.45 [−5.92, −2.99]; the upper end of the revision estimate's 90% CI stays below zero unless the assumption is off by about 3 pp (2.99) or more | 90% CIs | Suggestive; rests on an untestable assumption | 38–40 |
| K16 | Exp 1 | Which items were raised (exploratory) | several items raised: 3.62 pp larger loss; first-added item raised: 3.92 pp larger loss | p = .081; p = .040 | Exploratory | 17, 41 |
| K17 | Exp 1, 3 | Selective-absorption rule vs always passing on (carts up to €100: 11,503 in Exp 1, 7,471 in Exp 3; future-value adjustment €4 per completed order) | in-sample: revenue +9.06% (p < .001), adjusted profit +0.79% (p = .633); cross-validated: +9.71% (p < .001), +1.04% (p = .525), with profit above passing on in 3 of 5 folds; Exp 3 out of sample: +10.22%, +2.69% (no p-values); vs always absorbing out of sample: profit +5.54%, revenue −8.51% | — | Policy evaluation, off-policy (reweighted from the randomization; the rule was never run as an arm) | 25, 27–28, 47 |
| K18 | Exp 2 | Rule maximizing focal-order profit for recurring customers (no future-value adjustment) | always pass the rise on, within the data's range | — | Policy | 29 |
| K19 | Exp 1 | Completed orders consistent with cart splitting | absorption 4 purchasers (0.15%); pass-through 8 (0.37%) | — | Descriptive | 21 |

## Evidence mapping

| Evidence row | Key numbers | Comparison | Serves |
|---|---|---|---|
| `fabrizi-pass-through-purchase-2026` | K1, K2, K3, K4, K12 | Passing a within-cart rise on vs absorbing it, new and recurring customers: purchase and spending | `silent-rise-backlash` (Boundary), `fee-timing-fairness-boundary` (Boundary) |
| `fabrizi-rise-size-cart-value-2026` | K5, K6 | How the purchase loss varies with the euro size of the rise and the cart's value | `menu-threshold-is-fairness` (Context); question `menu-price-threshold-jnd-or-fairness-2026` |
| `fabrizi-removal-pathway-2026` | K7, K8, K9, K19 | What shoppers do after seeing the rise: remove the raised item first, then often abandon within minutes | Context for `fee-timing-fairness-boundary` and question `partitioning-drip-boundary-2026` (how shoppers respond to a late price change) |
| `fabrizi-later-purchasing-2026` | K10, K11 | Purchasing over the following 30, 60 and 90 days | Context: lasting effects of a cart-stage price change (compare `zhang-et-al-2020`) |
| `fabrizi-prior-exposure-2026` | K12, K13, K14 | Recurring customers: effect by earlier completed purchase with a within-cart rise | `tolerance-is-learned` (Boundary) |
| `fabrizi-revision-vs-price-level-2026` | K15 | Suggestive split of the loss into a higher-price part and a revision part | `silent-rise-backlash` (Boundary), `fee-timing-fairness-boundary` (Boundary); question `partitioning-drip-boundary-2026` |
| `fabrizi-selective-absorption-2026` | K17, K18 | Absorbing selected rises by size and cart value, vs always passing on or always absorbing | Context: firm practice on absorbing price changes |

Not evidence rows: K16 is exploratory and is mentioned in the size and
cart-value row's `boundary`; the incidence figures in What they did are
setting context. **These seven rows count as one source toward any
verdict.**

## Limits

- **One platform, one category, one country.** Over-the-counter
  pharmacy products in Italy, where the rise comes from a fulfilment
  rule that the info icon explains. Shoppers elsewhere, or facing a rise
  with no explanation, may react differently. The authors note that
  single-product purchases (travel, ride-hailing), where shoppers can't
  drop one item, may respond differently from multi-item carts.
- **The comparison is with no rise at all.** The experiment varies
  whether the rise is shown, not how it is shown. It does not compare
  showing the higher price upfront with revising it after selection;
  the paper's attempt at that split (K15) is observational and rests on
  an assumption it says cannot be tested.
- **Prior exposure is not randomized.** The smaller loss among
  customers with an earlier completed purchase involving a rise (K13) may
  reflect familiarity or selection: customers put off by such rises may
  have left or never completed those purchases. The authors say so. The
  result is p = .049, and two of three robustness checks are only at
  p < .10 (K14).
- **No attitudes measured.** No fairness, surprise or trust measures;
  everything is inferred from behaviour.
- **Not preregistered**, as far as the paper says; no data or code
  statement. The authors worked with the platform, which has adopted a
  rule from the paper; no funding or conflict statement is given.
- **Close calls and nulls.** The 90-day spending loss (p = .068), the
  slope difference by cart value (p = .074) and the several-items
  interaction (p = .081) are near the threshold. The adjusted-profit gain
  of the selective rule is not significant in sample or in
  cross-validation, where it beats passing on in only 3 of 5 folds; the
  out-of-sample estimates have no p-values; and the rule was never run
  as an experimental arm: every evaluation reweights the pass-through
  and absorption arms, limited to carts up to €100 (K17).
- **Short windows.** Purchase is measured at 48 hours and follow-up at
  90 days; the 30-day follow-up shows no detected change (K11).
- **Working paper**, first version read, not peer reviewed.

## How it connects

- **`tolerance-is-learned`** (claim, Open, Low). **Boundary.** The
  claim's second half says tolerance grows with exposure. Among
  recurring customers, those who had already bought through a
  within-cart rise lost 10.44 points less conversion when a new rise was
  passed on (K13). This is real purchasing that varies with past
  exposure: the current rise is randomized, but exposure is not, and the
  authors say familiarity and selection can't be separated. The result
  is a close call (p = .049; two of three robustness checks at p < .10).
  The exposure is to one platform's own, explained cart mechanism, not
  to price rises in general, and the stored test (Japan against a
  high-inflation market, or tolerance tracked across successive rises)
  is not met. It is consistent with "tolerance grows with exposure" in
  one setting and says nothing about the deflation half of the claim.
- **`silent-rise-backlash`** (hypothesis, Deferred). **Boundary.** The
  stored test needs matched silent and announced rises. Here the
  comparison is a visible rise against none. The appendix decomposition
  (K15) suggests that most of the loss comes from seeing a displayed
  price revised, not from the higher price. That is only loosely
  related: the benchmark is a higher price met without a revision, which
  is closer to upfront pricing than to a silent rise; the outcome is
  48-hour purchase rather than complaints or churn; and the split covers
  only rises up to 7.4% of cart value, under an assumption the authors
  say cannot be tested. The reopen condition (a matched silent and
  announced pair) is not met.
- **`fee-timing-fairness-boundary`** (hypothesis, Deferred).
  **Boundary.** The stored test is the same fee shown upfront or at
  checkout, measuring fairness and abandonment. Here the product's own
  price is revised after selection, fairness is not measured, and the
  paper sets its case apart from drip pricing. It extends the
  abandonment side to a new kind of late price change. It sits beside
  Santana et al. (2020) and Blake et al. (2021), already in the
  bibliography. Unlike Santana et al., the design varies whether a
  higher product price is charged, not when a fee is disclosed. Passing
  the rise on raised abandonment by about 10 points, mostly after
  shoppers first removed the raised item (K7–K9), which the authors read
  as consistent with a possible role for search costs, as in Santana et al.
- **`menu-threshold-is-fairness`** (hypothesis, Deferred). **Context.**
  Rises below €1 showed no detected effect on purchasing, and losses
  grew above that (K5). The bins are in euros: €1 is about 2.7% of the
  median €36.55 cart, below the roughly 5% the hypothesis is about. That fits a zone of indifference, but without a
  detection or fairness measure it cannot tell the two explanations the
  hypothesis contrasts apart.
- **Questions.** Bears on `partitioning-drip-boundary-2026` (a product
  price revised after selection is a third case beside partitioned fees
  and drip fees) and on `menu-price-threshold-jnd-or-fairness-2026`
  (K5).
- **Also related:** Zhang et al. (2020), already in the bibliography,
  found cart-targeted discounts had lasting effects on later purchasing;
  here a cart-stage rise lowers later purchasing (K10).

## Proposals

Routine (Claude files after the check):

- **`bibliography`**: new entry with structured title, authors, year,
  URL and the seven `evidence_ids`.
- **`evidence-rows`**: the seven rows in Evidence mapping, mechanism
  codes from `reference-price`, `price-change-communication` and
  `transaction-utility`, all marked as one source.
- **`claim-pointer-tolerance`**: add the prior-exposure row to
  `tolerance-is-learned` as **Boundary**. Status, confidence and
  `confidence_note` stay as they are.
- **`pointer-silent-rise`** and **`pointer-fee-timing`**: add the
  pass-through and revision rows to `silent-rise-backlash` and
  `fee-timing-fairness-boundary` as **Boundary**. Both stay Deferred;
  neither reopen condition is met.
- **`pointer-menu-threshold`**: add the rise-size row to
  `menu-threshold-is-fairness` as **Context**. It stays Deferred.

No decision proposals: nothing here meets a stored test well enough to
change a status.

## Version log

- 2026-12-10: SSRN version last revised Sept 26, 2026, read in full (47
  pages including the online appendix; PDF supplied by Utpal). Note
  drafted.
- 2026-12-10: independent check by a separate Claude session (verdict
  fixable; corrections re-checked in two rounds; result fixed). Routine
  proposals filed: bibliography, seven evidence rows, one claim pointer,
  three hypothesis pointers. Published. Pilot measures: note 2 of 4;
  candidates considered 11 (the mailbox shortlist, tier A first); the
  check caught 4 number or label errors and 13 interpretation issues,
  the most important being an overstated role for tolerance-is-learned.
