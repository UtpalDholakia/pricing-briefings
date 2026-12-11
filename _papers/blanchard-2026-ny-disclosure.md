---
bib_id: blanchard-2026-ny-disclosure
published: true
repository: ssrn
repository_id: '7808223'
paper_status: working-paper
versions:
- version_date: '2026-12-09'
  repository_version: null
  pages: 41
  file_sha256: '227d378e17a0f5eedefb5188c1fa6de2ff635791505fe5d67b3707a17e7240d9'
  read_on: '2026-12-10'
  text_route: uploaded
  materials_missing: ['preregistration documents (AsPredicted #321989, #322932, #326996) not read']
  change: first version read
text_read: full
design: [online-experiment]
outcome_type: [stated-intention, stated-attitude-or-belief]
stakes: hypothetical
total_analysed_n: 6094
population: 'Adults recruited through CloudResearch Connect (country of residence not stated)'
country: []
preregistered: partial
data_code: withheld-in-review
funding_conflicts: none-disclosed
selection_tier: A
links_checked_on: '2026-12-10'
links:
  claims:
  - {ref: personal-price-label-worse, role: Partial test, note: 'Labelled vs unlabelled at a fixed price; no uniform-price arm; prices not actually personalised.'}
  hypotheses:
  - {ref: algorithm-label-price-inference, role: Partial test, note: 'Measures belief that own data raised this retailer''s price, and expected prices elsewhere; price level not crossed with the label; relative price attractiveness showed no detected change; no guessed-price measure.'}
  - {ref: pledge-reassures-shoppers, role: Boundary, note: 'A no-raise statement (compatible with personalised discounts) beside a mandated label that already discloses personalisation, not a no-personalisation pledge; measures leaving and adding, not trust; no prior-knowledge split.'}
  - {ref: data-price-disclosure-reactance, role: Boundary, note: 'Stated intentions, not complaints, opt-outs or purchases.'}
  questions:
  - {ref: data-raised-price-disclosure-2026}
  - {ref: algorithm-label-inferences-2026}
  - {ref: personal-price-label-2026}
  - {ref: personalization-pledges-2026}
  trackers:
  - {file: laws, case_id: ny-algorithmic-pricing-label-2026, row: New York State, note: 'Tests the statutory text.'}
  - {file: laws, case_id: us-surveillance-pricing-laws-2026, row: Connecticut, note: 'Row lacks the effective date and discount exemption the paper describes; verify from the Act (proposal ct-tracker).'}
  - {file: laws, case_id: ftc-6b-personalized-pricing-2026, row: null, note: 'Context: possible source of behavioural data for the reactance hypothesis.'}
  related_bib: [oecd-2021, duani-barasch-morwitz-2024, kahneman-knetsch-thaler-1986, hufnagel-schwaiger-weritz-2022, priester-robbert-roth-2020]
mechanism_codes: [algorithm-attribution, personalization-fairness, motive-attribution]
tags: ["Academic research", "Algorithmic Pricing", "Disclosure", "Fairness", "Pricing Psychology"]
proposals:
- {id: bibliography, kind: bibliography, ref: _data/research/bibliography.yml, action: routine, status: done, decided_on: null}
- {id: evidence-rows, kind: evidence-rows, ref: _data/trackers/pricing_evidence.yml, action: routine, status: done, decided_on: null}
- {id: claim-pointer-label-worse, kind: claim-pointer, ref: personal-price-label-worse, action: routine, status: done, decided_on: null}
- {id: reactance-pointer, kind: claim-pointer, ref: data-price-disclosure-reactance, action: routine, status: done, decided_on: null}
- {id: ny-tracker, kind: tracker-update, ref: ny-algorithmic-pricing-label-2026, action: routine, status: done, decided_on: null}
- {id: ct-tracker, kind: tracker-update, ref: us-surveillance-pricing-laws-2026, action: routine, status: waiting, decided_on: null}
- {id: discount-wording-question, kind: new-question, ref: discount-wording-disclosure-2026, action: routine, status: done, decided_on: null}
- {id: graduate-algorithm-label, kind: hypothesis-graduation, ref: algorithm-label-price-inference, action: decision, status: done, decided_on: '2026-12-10', options: [Keep deferred, Graduate narrow claim, Discuss], recommended: Keep deferred}
- {id: pledge-slot, kind: testing-slot, ref: pledge-reassures-shoppers, action: decision, status: done, decided_on: '2026-12-10', options: [Wait for free slot, Swap in now, Graduate as Contested, Discuss], recommended: Wait for free slot, options_need_note: [Swap in now]}
note_status: checked
written_by: claude
written_on: '2026-12-10'
check:
  by: 'separate Claude session (independent checker, given only the check packet)'
  checked_on: '2026-12-10'
  version_checked: '2026-12-09'
  result: fixed
  corrections:
  - {item: 'K20 and fairness row, Study 3A', was: 'statutory minus none', now: 'personal data only minus none; statutory minus algorithm only; no statutory-vs-none contrast', page: 31}
  - {item: 'K14 third contrast', was: 'statutory vs algorithm only', now: 'algorithm only vs statutory; added personal data only vs statutory (p = .336)', page: '14, 16'}
  - {item: population, was: 'US adults', now: 'country not stated', page: '5, 22'}
  - {item: 'NY arguments', was: 'both from briefs; argued Oct 19', now: 'NRF complaint and EPIC amicus; October 2026, Oct 19 per the paper''s reference', page: '2, 20, 21'}
  - {item: 'pledge-reassures-shoppers role', was: 'Partial test', now: 'Boundary', page: 9}
  - {item: 'graduate-algorithm-label', was: 'graduate a claim', now: 'two options, (a) don''t graduate yet recommended; narrower wording for (b)', page: null}
  - {item: 'added results', was: null, now: 'K23 relative price attractiveness, K24 total effects, discount-vs-none fairness, both Maple predictions, limits (no real personalisation, one attention check, unfamiliar retailer)', page: '28-37'}
recheck_after: '2027-03-10'   # three months: decisions pending
---

## In brief

New York requires retailers that set a price with personal data to show
"THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA." beside
it. Blanchard holds each offer fixed in a simulated grocery-pickup app
and varies only the disclosure. Across six studies, seeing the
statutory text raised the share who said they would go to another
retailer (in Study 2A, abandon the order), and in Study 1 it raised the share who believed their data had pushed their
price up. The paper finds little evidence that a retailer's no-raise
statement or an advance notice at app setup reduced the increase in
intentions to leave. The statement did recover some intention to buy, and the
notice's interaction estimate is imprecise. For a discounted offer,
saying "discount" instead of "price" led fewer to intend to leave,
though not significantly at .05 (p = .058), and more to intend to buy
(p = .043).
All outcomes are stated intentions and ratings in hypothetical
shopping.

## What they did

- **Study 1** (Target, cereal; preregistered). No disclosure (n = 465)
  vs statutory (n = 480). After the choice, participants rated whether
  six factors made their price higher or lower than Target would
  otherwise have shown. 945 analysed after removing 2 duplicates and 60
  attention-check failures from 1,007 records.
- **Study 2A** (Target, snacks; primary comparison preregistered as
  confirmatory, explanation comparisons preregistered as exploratory).
  No disclosure (301), statutory (298), statutory plus Target's wording
  that it doesn't use personal information to raise prices, with a FAQ
  link (303). "Leaving" here means abandoning the pickup order.
- **Study 2B** (Food Bazaar, juice; not preregistered). 2 × 2: an
  onboarding notice ("we use your shopping activity … to help determine
  the prices shown to you") × product-page disclosure (171 / 172 / 176
  / 164).
- **Study 3A** (Food Bazaar, juice; not preregistered). 2 × 2 wording:
  algorithm mentioned or not × personal data mentioned or not (248 /
  247 / 254 / 257).
- **Study 3B** (Food Bazaar, juice; not preregistered). Every juice $1
  off. No disclosure (251), statutory "price" (248), "discount" in
  place of "price" (253).
- **Pilot** (Food Bazaar, cereal; not preregistered). No disclosure
  (196), algorithm only (201), statutory (205).
- **Maple Market** (fictitious retailer, cereal; preregistered). The
  same three arms as 3B (407 / 405 / 392). Participants spread 20 balls
  across nine price bands for what another retailer would charge. No
  shopping choice.
- Fairness (four 7-point items) and data-use appropriateness (1–5)
  were measured after the choice in 2A, 2B, 3A, 3B and the pilot, with
  relative price attractiveness ("How good a price…", 1–5, 3 =
  average). The author treats their mediation as exploratory.
- No study actually personalised prices; every arm saw the same offer.

## What they found

PDF pages match the printed page numbers.

| # | Study | Comparison | Values (n per arm) | Test | Status | Page |
|---|---|---|---|---|---|---|
| K1 | 1 | Leave Target: none vs statutory | 7.1% (465) → 16.9% (480) | b = 0.977, SE 0.218, p < .001 | Prereg. primary | 7 |
| K2 | 1 | Add cereal: none vs statutory | 66.9% → 53.8% | with cereal fixed effects b = −0.551, SE 0.137, p < .001 | Prereg. secondary | 4, 24 |
| K3 | 1 | Believe own data raised price (above midpoint) | 28.6% → 46.7% | b = 0.781, SE 0.137, p < .001 | Prereg. | 8 |
| K4 | 1 | Indirect effect on leaving via own-data belief (only significant one of six) | 0.1012 log-odds | 95% CI [0.0153, 0.2080] | Parallel mediation; not stated as preregistered | 8 |
| K5 | 2A | Abandon order: none vs statutory | 5.0% (301) → 18.8% (298) | b = 1.484, SE 0.304, p < .001 | Prereg. confirmatory | 10 |
| K6 | 2A | Abandon: statutory vs + explanation | 18.8% vs 16.5% (303) | b = −0.158, SE 0.214, p = .462 | Prereg. exploratory | 11 |
| K7 | 2A | Add snack: none / statutory / + explanation | 68.8 / 49.3 / 57.8% | expl. vs statutory b = 0.340, SE 0.164, p = .039; vs none p = .005 | Prereg. exploratory | 11 |
| K8 | 2A | Opened pricing FAQ | 9 of 303 (3.0%) | — | Descriptive | 25 |
| K9 | 2B | Another retailer: none / statutory, without notice | 0.0% (171) / 3.5% (172) | — | — | 13 |
| K10 | 2B | Another retailer: none / statutory, with notice | 0.6% (176) / 6.1% (164) | — | — | 13 |
| K11 | 2B | Disclosure effect; disclosure × notice | — | b = 2.491, SE 0.847, p = .003; interaction b = −0.521, SE 1.720, p = .762 (bias-reduced logit) | Not prereg. | 13 |
| K12 | 2B | Add juice: none / statutory without notice; none / statutory with notice | 90.6 / 80.2%; 84.1 / 75.0% | disclosure b = −0.695, SE 0.209, p < .001; notice b = −0.420, SE 0.206, p = .041 | Not prereg. | 13 |
| K13 | 3A | Leave: none / algorithm / personal data / statutory | 6.0 (248) / 9.7 (247) / 12.6 (254) / 15.6% (257) | statutory vs none b = 1.052, SE 0.317, p < .001; interaction b = −0.268, SE 0.427, p = .529 | Not prereg. | 4, 14 |
| K14 | 3A | Leave: personal data only vs none; algorithm only vs none; algorithm only vs statutory; personal data only vs statutory | — | b = 0.806, SE 0.327, p = .014; b = 0.514, SE 0.342, p = .133; b = −0.538, SE 0.275, p = .051; b = −0.246, SE 0.256, p = .336 | Not prereg. | 14–16 |
| K15 | 3A | Add juice: none vs statutory | 69.8 → 61.1% | b = −0.385, SE 0.188, p = .041 | Not prereg. | 26 |
| K16 | 3B | Leave: none / price / discount | 6.0 (251) / 14.1 (248) / 8.7% (253) | price vs none b = 0.950, SE 0.323, p = .003; discount vs price b = −0.545, SE 0.288, p = .058; discount vs none b = 0.404, SE 0.347, p = .244 | Not prereg. | 16 |
| K17 | 3B | Add juice: none / price / discount | 70.1 / 59.7 / 68.4% | price vs none b = −0.461, SE 0.189, p = .015; discount vs price b = 0.379, SE 0.187, p = .043 | Not prereg. | 36 |
| K18 | Pilot | Leave: none / algorithm / statutory | 5.6 (196) / 15.4 (201) / 21.0% (205) | statutory vs none b = 1.496, SE 0.355, p < .001; algorithm vs none b = 1.121, SE 0.367, p = .002 | Not prereg. | 28 |
| K19 | Maple | Mean probability another retailer charges more: none / statutory / discount | 31.4 (407) / 33.2 (405) / 33.8% (392) | statutory vs none b = 1.148 pp, SE 1.864, p = .538; discount vs statutory b = 1.753 pp, SE 1.949, p = .369 | Prereg. primary; neither preregistered prediction (decrease with statutory vs none; increase with discount vs statutory) supported | 37, 39 |
| K20 | 2A, 2B, 3B, pilot; 3A | Fairness (7-pt), statutory minus none; in 3A, effect of mentioning personal data | 2A −0.551 (SE 0.138); 2B −1.031 without notice, −1.188 with; 3B −0.701 (SE 0.135); pilot −0.716 (SE 0.174). 3A: personal data only minus none −0.777 (SE 0.147); statutory minus algorithm only −0.315 (SE 0.147); no statutory-vs-none contrast reported | all p < .05 | Exploratory, after choice | 30, 31, 33, 35 |
| K21 | 2A, 2B, 3B, pilot | Data-use appropriateness (1–5), statutory minus none | 2A −0.676; 2B −0.951 / −0.867; 3B −0.719 (SE 0.095); pilot −0.680 | all p < .001 | Exploratory, after choice | 30, 31, 33, 35 |
| K22 | 3B | Discount minus price: fairness; appropriateness. Discount minus none: fairness; appropriateness | +0.430 (SE 0.134); +0.385 (SE 0.095). −0.271 (SE 0.134); −0.334 (SE 0.095) | p = .001; p < .001. p = .044; p < .001 | Exploratory | 30 |
| K23 | 2A, 2B, 3A, 3B, pilot | Relative price attractiveness (1–5), statutory minus none; in 3A, effect of mentioning personal data | 2A +0.026 (SE 0.060); 2B −0.041 without notice, +0.164 with notice (interaction +0.205, p = .047); 3A +0.118 without algorithm mention, −0.002 with; 3B +0.033 (SE 0.063); pilot −0.048 | 2A p = .658; 2B p = .570 / .025; 3A p = .066 / .972; 3B p = .598; pilot p = .605; little evidence of indirect associations through this measure | Exploratory, after choice | 30, 31, 33, 35 |
| K24 | 3B | Total effect of discount wording vs none, from the decomposition | adding −0.127 log-odds, 95% CI [−0.515, 0.239]; leaving +0.409, 95% CI [−0.288, 1.171] | intervals include zero; subsample with all three measures (N = 738) | Exploratory | 36 |

## Evidence mapping

| Evidence row | Key numbers | Comparison | Serves |
|---|---|---|---|
| `blanchard-label-exit-intent-2026` | K1, K2, K5, K7 (none vs statutory), K9–K12 (disclosure), K13, K15, K16–K17 (price vs none), K18 | Replication set, six studies: statutory label vs none, at a fixed offer, on intent to leave and to buy. Keeps each study's setting; 2A "leave" = abandon order | `personal-price-label-worse` (Partial), `data-price-disclosure-reactance` (Boundary) |
| `blanchard-label-own-data-belief-2026` | K3, K4 | Label vs none on belief that own data raised this retailer's price (Study 1); mediation | `algorithm-label-price-inference` (Partial) |
| `blanchard-label-prices-elsewhere-2026` | K19 | Label vs none (and discount wording) on expected prices at another retailer: no detected change | `algorithm-label-price-inference` (Partial) |
| `blanchard-label-fairness-2026` | K20, K21, K23 | Replication set, five studies: label vs none on fairness, data-use appropriateness and relative price attractiveness, measured after the choice | `personal-price-label-worse` (Partial), `algorithm-label-price-inference` (Partial) |
| `blanchard-no-raise-explanation-2026` | K6, K7, K8 | Retailer's no-raise statement beside the label vs label alone | `pledge-reassures-shoppers` (Boundary) |
| `blanchard-advance-notice-2026` | K9–K12 | Onboarding notice × label; imprecise interaction | Context for `pledge-reassures-shoppers`; question `data-raised-price-disclosure-2026` |
| `blanchard-label-wording-components-2026` | K13, K14, K18 | Algorithm vs personal-data mentions; the pilot, fielded before 3A, with an algorithm-only arm | Context for `algorithm-label-price-inference`; compare `duani-barasch-morwitz-2024` |
| `blanchard-discount-wording-2026` | K16, K17, K22, K24 | "Discount" vs "price" wording for the same discounted offer | New question `discount-wording-disclosure-2026` |

Not evidence rows: K8 appears only inside the explanation row; Study
1's five other price attributions are context, mentioned in the
own-data row's `result`; attention-check exclusions go in Limits.
**These eight rows count as one source toward any verdict.**

## Limits

- **Hypothetical stakes, stated intentions.** No money changed hands,
  and nobody actually left. Base rates of leaving with no disclosure
  ranged from 0.0% to 7.1%, so absolute shares aren't forecasts.
- **Exposure was guaranteed.** The label sat under the price on the one
  product page shown. This measures the effect of noticing it in a
  hypothetical app. Real exposure could be weaker, because shoppers
  may overlook disclosures (the paper cites Loewenstein et al. 2014;
  the repo's OECD 2021 row found disclosures did little for whether
  participants could identify personalised pricing), or stronger,
  because the price really is personalised and money is at stake.
- **Online panel** recruited through CloudResearch Connect; the paper
  doesn't state participants' country. Only Study 1 had an attention
  check (60 of 1,007 records failed it).
- **No real personalisation.** Every arm saw the same offer, so the
  label was never true of how the price was set.
- **Food Bazaar was unfamiliar.** Only 25 of 683 (3.7%) in Study 2B had
  bought groceries there; the scenario supplied the shopping history the
  advance notice referred to.
- **Partial preregistration.** Studies 1 and 2A (primary) and Maple
  Market were preregistered; 2B, 3A, 3B and the pilot were not. The
  preregistrations themselves weren't read.
- **Close calls.** Discount vs price on leaving (p = .058); statutory
  vs algorithm-only (p = .051); explanation on adding (p = .039); notice
  on adding (p = .041).
- **Sparse cells in 2B** (0 of 171 in one cell). The interaction
  estimate (SE 1.72) is too imprecise to show the notice doesn't help.
- **Process measures came after the choice**, and the mediation is
  exploratory. Lower fairness may partly be a rationalisation of the
  choice. Not every pair of arms was compared directly (for example,
  algorithm-only vs personal-data-only in 3A).
- **Single author, first version**; not peer reviewed; replication
  materials withheld during review.

## How it connects

- **`algorithm-label-price-inference`** (hypothesis, Deferred).
  **Partial test.** The stored test crosses the label with price level
  and measures fairness and guessed prices. Blanchard holds price
  fixed. It finds the label raises the belief that the shopper's own
  data raised *this retailer's* price (K3, one study, measured after
  the choice) and lowers fairness ratings (K20, exploratory, other
  studies). In a separate study with a discounted offer, there was no
  detected change in the expected probability that another retailer
  charges more (K19). The paper's closest measure of a price-level
  inference, how good a price shoppers judged the offer to be, showed
  no detected change for statutory vs none in 2A, 3B, the pilot and 2B
  without the notice; it rose in 2B with the notice; and in 3A
  mentioning personal data made no detected difference (K23). So this
  measure gives no support for the hypothesis's "buyers infer the price
  is higher" half (no detected change, not evidence of none). Untested: label × actual price level, and guessed
  prices.
- **`pledge-reassures-shoppers`** (hypothesis, Deferred, queued for
  the next Testing slot). **Boundary.** The stored test is a
  no-personalisation pledge, measuring trust and purchase intention,
  split by prior knowledge of personalised pricing. Study 2A tests a
  different treatment: a no-raise statement, which allows personalised
  discounts, shown beside a mandated label that already says the price
  was personalised, so the pledge's predicted mechanism (not reminding
  shoppers that personalisation is possible) can't operate. It measures
  leaving and adding. Little evidence it reduced leaving (K6); it
  recovered some adding (K7). Untested: trust, the prior-knowledge
  split, and a pledge without a mandated label.
- **`data-price-disclosure-reactance`** (hypothesis, Deferred).
  **Boundary.** The direction fits, but the stored test needs
  complaints, opt-outs or purchases.
- **`personal-price-label-worse`** (claim, Open, Low). **Partial
  test.** Labelled vs unlabelled at a fixed price, with lower fairness
  and more intent to leave. No uniform-price arm, and prices weren't
  actually personalised.
  It sits beside Hufnagel et al. (2022) and Priester et al. (2020),
  already filed for this claim, which vary knowledge of personalisation
  and its granularity rather than a label. It also sits beside OECD
  (2021), filed as a Boundary pointer, where disclosures did little for
  participants' ability to identify personalised pricing and no
  purchase effect was confirmed. One possible reconciliation is that
  the effect depends on the label being noticed; this paper made sure
  it was.
- **`ny-algorithmic-pricing-label-2026`** (laws, New York row). The
  first test of the statutory text that we have found. The paper is
  dated Dec 9, 2026; by its account the Second Circuit heard argument
  in October 2026 (its reference gives Oct 19), so the paper postdates
  the argument and informs the policy debate. The paper reports that
  the National Retail Federation's complaint argued shoppers would
  infer their data raised their price, and that EPIC's amicus brief
  argued informed shoppers may shop around. Both are attributed to the
  paper; the tracker doesn't yet record them.
- **`us-surveillance-pricing-laws-2026`** (laws, Connecticut row). The
  paper describes Connecticut's provisions as effective July 2027, with
  "increased" wording and an exemption for discounted online offers
  (citing Public Act 26-130, §11), and as generally prohibiting
  surveillance pricing by retail sellers and third-party delivery
  services, with exceptions. The tracker row records none of this. Until it is verified (`ct-tracker`), the note attributes it to
  the paper.
- **`ftc-6b-personalized-pricing-2026`** (context). A possible future
  source of the behavioural data the reactance hypothesis needs.

## Proposals

Routine (Claude files after the check):

- **`bibliography`**: new entry with structured title, authors, year
  and URL, and the eight `evidence_ids`.
- **`evidence-rows`**: the eight rows in §4, mechanism codes
  `algorithm-attribution`, `personalization-fairness`,
  `motive-attribution`, each marked as part of one source.
- **`claim-pointer-label-worse`**: add the exit-intent and fairness
  rows to `personal-price-label-worse` as **Partial test**. Status
  stays Open; `confidence_note` mentions the noticing boundary.
- **`reactance-pointer`**: add the exit-intent row to
  `data-price-disclosure-reactance` as **Boundary** (filed as a
  pointer, not logged as a hunt).
  Status stays Deferred.
- **`ny-tracker`**: a dated update on the New York story
  (`stories.yml`) saying the paper exists and what it tests, with the SSRN link. No claim about the
  litigation beyond what the row already sources.
- **`ct-tracker`**: verify the effective date, wording, discount
  exemption and general prohibition from Public Act 26-130 (cga.ct.gov) and update the
  Connecticut row. Only then does the note drop its attribution.
- **`discount-wording-question`**: new question at default priority,
  "Does disclosure wording that names a discount rather than a price
  reduce exits for personalised discounts in real purchases?"

For Utpal to decide:

- **`graduate-algorithm-label`**: two options.
  **(a) Don't graduate yet (recommended; button "Keep deferred").** File the rows as partial
  evidence on `algorithm-label-price-inference` and leave it Deferred.
  The stored test's core arms (label × price level, guessed prices)
  haven't been run, all eight rows count as one source, and the
  price-attractiveness rating (K23) gives no support for the "infer
  the price is higher" half (no detected change, not evidence of
  none).
  **(b) Graduate a narrow claim, status Open (button "Graduate narrow claim"):** "In hypothetical online
  grocery orders at a fixed price, participants shown New York's 'set
  by an algorithm using your personal data' label were more likely to
  report that their own data raised this retailer's price (one study)
  and rated the price less fair (exploratory, measured after the
  choice, several studies); in a separate study with a discounted
  offer, there was no detected change in the expected probability that
  another retailer charges more." The untested part (label × price
  level, guessed prices) becomes a new Deferred hypothesis with
  `from_claim`.
- **`pledge-slot`**: Testing is full (20 of 20), and this hypothesis is
  already first in line for the next free slot. Options: (a) "Wait for
  free slot": file Study 2A as boundary evidence, and the hypothesis
  takes the next free slot as already decided (default); (b) "Swap in
  now": swap it in now for a Testing hypothesis you name in the note;
  (c) "Graduate as Contested". Option (c) isn't
  recommended, because the stored test (a no-personalisation pledge,
  trust, prior-knowledge split) hasn't been run.

## Version log

- 2026-12-10: version dated Dec 9, 2026 read in full (41 pages,
  uploaded by Utpal). Note drafted.
- 2026-12-10: independent check by a separate Claude session (verdict
  fixable). Corrections made and re-checked in two rounds; result
  fixed. Routine proposals filed: bibliography, eight evidence rows,
  two claim pointers, one hypothesis pointer, New York story update,
  new question. `ct-tracker` waits: the Connecticut Act couldn't be
  opened yet. Published.
- 2026-12-10: Utpal decided both decision proposals (issue #19):
  `graduate-algorithm-label`, Keep deferred (three rows filed on the
  hypothesis as Partial test pointers); `pledge-slot`, Wait for free
  slot (Study 2A filed as a Boundary pointer). Both done.
