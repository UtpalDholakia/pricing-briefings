---
title: "When an astronomical asking price becomes the realized price: Technical note"
author: "Utpal Dholakia"
date: 2026-12-24
summary: "How provider win rates vary with the size of the ask in 3.65 million contested line items from federal arbitration under the No Surprises Act in 2025."
math: true
data_source: {name: "Federal IDR public use files, 2025 (CMS)", url: "https://www.cms.gov/nosurprises/policies-and-resources/reports"}
companion_posts: []          # add {title, url} when the Substack post is published
---

## Abstract

Final-offer arbitration is meant to moderate offers by making extreme ones likely to lose. This note tests that premise with 3.65 million contested line items from federal arbitration under the No Surprises Act in 2025. Provider win rates change little with the size of the provider’s offer. Providers won 88.8% of line items when they asked for 2 to 3 times the Qualifying Payment Amount (QPA) and 82.5% when they asked for 100 times or more. In comparisons within the same provider, service code, and plan, doubling the offer is associated with a change of -0.3 percentage points in the win rate. Because a losing provider still receives the plan’s offer, an ask of 10 to 25 times the QPA matches the expected value of a 2 to 3 times ask at a win rate of 9.6%. The observed rate is 80.9%.

The arbitrator’s identity explains more of the variation in who wins than the offer does, and the offer explains more of the variation in the size of the award. With filer, state, plan, service code, dispute type, and offer range held fixed, provider win rates differ by 45 percentage points between arbitrators. All estimates are associations. Offers are chosen by the parties, arbitrators are rarely assigned at random, and the data record awards, not payments.

**Keywords:** final-offer arbitration; No Surprises Act; independent dispute resolution; reference prices; health care prices

**JEL codes:** C78, D74, I11, I13, K41

## 1. Introduction

The No Surprises Act has protected patients in the United States from most surprise out-of-network bills since January 2022. When the provider and the health plan can’t agree on a payment, either may take the dispute to federal independent dispute resolution (IDR). Each side submits one offer, and a certified private arbitrator must select one of the two. The plan’s Qualifying Payment Amount (QPA), which is generally its median contracted rate for the service in the region, is one of the factors the arbitrator considers.

Parties initiated about 2.56 million disputes in 2025, more than in 2022 through 2024 combined ([Rosso and Shen, 2026](https://www.everycrsreport.com/reports/R49534.html)). The administrative fee was \$115 per party. Arbitrator fees ranged from \$200 to \$840 for a single dispute, and the losing party bears them.

This note documents the analysis behind a companion post in *The Pricing Conundrum*. It addresses four questions:

1.  How does the provider’s probability of winning vary with the size of its offer?

2.  How low would the win rate have to fall before a high offer became less profitable than a moderate one?

3.  How much do outcomes vary with the arbitrator, compared with the offer?

4.  How do plans’ offers and defaults relate to outcomes?

Two results have close precedents. Gordon et al. (2026) report a similarly flat relationship between offer and win rate for one insurer’s planned procedures. Klapper et al. (2026) find that plan offers near the QPA don’t change the odds of winning. The contribution here is to document the offer relationship across the full 2025 federal data, to express it as a break-even win rate, and to compare the same filer’s outcomes across named arbitrators.

## 2. Related literature and conceptual framework

### 2.1 Related literature

Stevens (1966) proposed final-offer selection as a remedy for the chilling effect of conventional arbitration, in which parties take extreme positions because they expect a compromise. Farber (1980) formalized the mechanism. Each party trades a better outcome if it wins against a lower probability of winning. Priest and Klein (1984) show why disputes that reach a decision are not a random sample of all disputes.

Several studies use the federal IDR data. [Chartock and Whaley (2025)](https://www.tse-fr.eu/sites/default/files/TSE/documents/sem2025/ecopub/chartock.pdf) fit a structural final-offer model to decisions from the third quarter of 2023. They estimate that arbitrators’ preferred award averages about 11 times the QPA. The paper’s text and tables report different standard deviations, so none is cited here. [Valtadoros (2026)](https://academic.oup.com/healthaffairsscholar/article/4/10/qxag265/8842563) finds provider win rates from 45% to 93% across arbitrators. [Gordon et al. (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13714902/), all employees of Elevance Health, report provider win rates of 88.3% for offers below 10 times the median contracted rate and 89.5% for offers above 400 times. [Klapper et al. (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13592378/) estimate an odds ratio of 1.01 for plan offers within 5% of the QPA.

### 2.2 Framework

Let *p* be the provider’s offer, *h* the plan’s offer, and *w(p)* the probability that the arbitrator selects the provider. The provider’s expected award is:

$$
V(p) = w(p)\,p + [1 - w(p)]\,h
$$

The plan’s offer is a floor: a provider that loses still receives *h*. In the standard model, the arbitrator has a preferred award drawn from a distribution *G* and selects the closer offer, so for *p* \> *h*:

$$
w(p) = 1 - G\left(\frac{p + h}{2}\right)
$$

Raising the offer lowers the probability of winning. An interior optimum requires the loss in probability to offset the gain in the award:

$$
-\,w'(p)\,(p - h) = w(p)
$$

If *w(p)* is nearly flat, this condition fails at observed offers, and the expected award rises with the ask. The break-even win rate measures the size of the penalty that would be needed. Relative to a reference offer *p₀*, it is the win rate at which a higher offer *p* has the same expected award:

$$
w^{\ast}(p) = \frac{V(p_0) - h}{p - h}
$$

If the loser also pays an arbitrator fee *F*, losing yields *h* − *F*, and the break-even win rate becomes:

$$
w_F^{\ast}(p) = \frac{w(p_0)\,p_0 + [1 - w(p_0)](h - F) - (h - F)}{p - (h - F)}
$$

This calculation assumes a risk-neutral provider and ignores effects on future network negotiations.

## 3. Data

### 3.1 Source and sample

The data are the [Federal IDR public use files](https://www.cms.gov/nosurprises/policies-and-resources/reports) for the four quarters of 2025, published by the Centers for Medicare & Medicaid Services (CMS). I use the emergency and non-emergency file and exclude air ambulance disputes. The files cover disputes that closed with a payment determination. They omit disputes that were ineligible, withdrawn, or settled. The analyses were run on December 18 to 24, 2026, and repeated on December 24 from a fresh download.

**Table 1. Sample construction, 2025**
{: #table-1 .table-title}

| Step | Line items |
|---|--:|
| All line items | 5,728,139 |
| Less components of bundled services, which have no offer of their own | 287,187 |
| Line items with a decision | 5,440,952 |
| Less default decisions | 1,256,812 |
| Contested line items | 4,184,140 |
| Less line items without both offers as a multiple of the QPA | 535,581 |
| **Main sample** | **3,648,559** |

The decided line items belong to 2,180,938 disputes. The main sample covers 1,663,137 disputes and 456 filers, identified by the provider’s email domain. Almost all of the exclusions in the last step (534,946) are line items for which the QPA was not reported. Providers won 82.7% of those, compared with 85.6% of the main sample.

Analyses that use logarithms drop 903 line items with a provider offer of zero, leaving 3,647,656.

Arbitrators are named only from the third quarter. Arbitrator analyses therefore use July through December 2025.

### 3.2 Variables

- **Provider win:** equals 1 if the arbitrator selected the provider’s offer.

- **Provider offer and plan offer:** each side’s offer divided by the plan’s QPA for the line item.

- **Award:** the selected offer divided by the QPA.

- **Relative QPA:** the line item’s QPA divided by the median QPA for the same service code and region.

- **Relative offer:** the provider’s offer divided by the median provider offer for the same service code and region. The companion post calls this median the comparable provider asking price (CPAP).

- **Default:** a decision in which only one party submitted an offer and paid its fees.

- **Filer and plan:** the email domains of the provider side and the plan side. A filer may be a practice, a hospital system, or a company that manages disputes for many practices.

### 3.3 Descriptive statistics

In the main sample, the median provider offer is 4.56 times the QPA, the median plan offer is 1.00, and the median award is 3.85. Offers are highly concentrated by filer. HaloMD accounts for 18.7% of all decided disputes and TeamHealth for 13.4%. Texas accounts for 44% of line items. Self-insured employer plans account for 69% of all line items and 75% of the main sample.

Some offers are probably data-entry errors. In one contested dispute over a level-4 emergency visit in the Houston area, the QPA and the plan’s offer were \$341.94, the provider’s recorded offer was \$263,442,351, and the recorded decision favored the provider. The files don’t show whether the arbitrator saw that figure. I keep such records and report medians and win rates, which they barely affect. I don’t report mean awards.

## 4. Empirical methods

### 4.1 Win rates by offer size

I group line items into seven ranges of the provider’s offer and report the win rate in each. Three robustness checks repeat the comparison for line items with a typical QPA (relative QPA between 0.8 and 1.25), for single-item disputes only, and without the largest filer and the arbitrator most favorable to providers. A fourth replaces the QPA with the median provider offer for the same service and region.

Line items are not independent. Many share a dispute, and a few filers account for a large share of cases. Standard errors are clustered by filer unless noted. Clustering by dispute gives much smaller standard errors.

### 4.2 Within-provider comparison

Providers that ask for more may differ from those that ask for less. To hold the provider fixed, I estimate a linear probability model:

$$
y_i = \alpha_{g(i)} + \beta \ln r_i + \varepsilon_i
$$

Here *y* indicates a provider win, *r* is the relative offer, and *g* is a group defined by National Provider Identifier (NPI), service code, and plan. Groups need at least five line items and some variation in offers. The effect of doubling the offer is *β* ln 2.

The NPI is not reported for 333,172 line items in the main sample. Pooling them treats many providers as one, so the preferred estimates exclude them. Estimates for all line items are shown for comparison.

### 4.3 Break-even win rates

I apply the formulas in Section 2.2 to the median provider offer and median plan offer in each range, with the 2 to 3 times range as the reference. The fee version sets *F* to 2.13 times the QPA, which is a \$500 median arbitrator fee divided by the \$234.48 median QPA in single disputes.

### 4.4 Offer and arbitrator compared

I compare the R² of linear models with and without indicators for the arbitrator and for 20 quantile groups of the offer. Controls are indicators for service code (300 most frequent), state, filer (150), plan (100), and dispute type. The sample is 1,960,518 contested line items from July through December. The outcomes are a provider win and the log of the award.

### 4.5 Arbitrator differences

I compare arbitrators within cells defined by filer, state, plan, dispute type, service code, and offer range (six ranges). Two estimators are reported.

The *within-cell mean* averages each line item’s deviation from its cell mean and adds the overall mean. Each cell mean includes the arbitrator’s own decisions, so the estimator pulls arbitrators toward one another, most of all when one arbitrator decides much of a cell.

The *fixed-effects* estimator avoids this problem by estimating arbitrator and cell effects jointly:

$$
y_i = \theta_{a(i)} + \lambda_{c(i)} + u_i
$$

Here *a* is the arbitrator and *c* is the cell. I rescale the estimates to have the sample’s mean win rate. The adjusted rates are linear predictions and are not bounded by 0% and 100%. Cells with only one arbitrator don’t contribute to either estimator, which leaves 1,644,785 of 1,974,423 line items.

## 5. Results

### 5.1 Win rates by offer size

Providers win more than 80% of contested line items in every offer range, and the median award rises nearly one for one with the ask.

**Table 2. Provider win rate and median award by provider offer**
{: #table-2 .table-title}

| Provider offer (multiple of QPA) | Line items | Win rate (%) | SE | Median provider offer | Median plan offer | Median award |
|---|--:|--:|--:|--:|--:|--:|
| Under 2 | 423,344 | 85.0 | 2.2 | 1.58 | 1.00 | 1.51 |
| 2 to 3 | 665,682 | 88.8 | 1.7 | 2.51 | 1.00 | 2.46 |
| 3 to 5 | 884,372 | 87.8 | 1.6 | 3.85 | 1.00 | 3.76 |
| 5 to 10 | 848,454 | 85.4 | 2.2 | 6.80 | 1.00 | 6.42 |
| 10 to 25 | 512,335 | 80.9 | 2.5 | 13.89 | 1.11 | 12.46 |
| 25 to 100 | 235,633 | 81.3 | 1.9 | 40.84 | 1.00 | 35.65 |
| 100 or more | 78,739 | 82.5 | 1.1 | 161.09 | 1.00 | 144.03 |

*Ranges include their lower bound. Standard errors (SE), in percentage points, are clustered by filer.*

Relative to the 2 to 3 range, the win rate is 7.9 points lower at 10 to 25 times the QPA (SE 2.5) and 6.4 points lower at 100 times or more (SE 2.1). The decline is statistically distinguishable from zero but small.

The pattern holds across the three subsamples in Table 3.

**Table 3. Provider win rate (%) by provider offer, robustness checks**
{: #table-3 .table-title}

| Provider offer (multiple of QPA) | Main sample | Typical QPA | Single disputes | Excluding HaloMD and IPRO |
|---|--:|--:|--:|--:|
| Under 2 | 85.0 | 85.3 | 87.3 | 84.4 |
| 2 to 3 | 88.8 | 90.5 | 89.2 | 88.9 |
| 3 to 5 | 87.8 | 89.3 | 88.1 | 87.7 |
| 5 to 10 | 85.4 | 87.1 | 83.9 | 84.4 |
| 10 to 25 | 80.9 | 82.4 | 80.4 | 79.0 |
| 25 to 100 | 81.3 | 82.1 | 83.3 | 79.6 |
| 100 or more | 82.5 | 83.3 | 84.1 | 80.8 |

*IPRO is Island Peer Review Organization. Its cases can be excluded only from July, when arbitrators are named.*

Among contested emergency visits (service codes 99283 to 99285) with a provider offer of \$10,000 or more, providers won 67.6% of 24,993 line items. The median QPA for these line items is \$2,137 and the median plan offer is \$1,516. The median provider offer is 8 times the QPA, and 46% of the line items are bundled services.

### 5.2 Offers relative to other providers

A penalty does appear when offers are compared with what other providers ask. The win rate falls steadily above the regional median, but even offers at 10 to 25 times the median win 71.9% of the time.

**Table 4. Provider win rate by offer relative to the median provider offer for the same service and region**
{: #table-4 .table-title}

| Provider offer (multiple of median provider offer) | Line items | Share (%) | Win rate (%) | SE |
|---|--:|--:|--:|--:|
| Under 2 | 3,319,873 | 91.0 | 86.4 | 1.7 |
| 2 to 3 | 137,929 | 3.8 | 79.1 | 2.4 |
| 3 to 5 | 99,218 | 2.7 | 77.5 | 2.8 |
| 5 to 10 | 57,667 | 1.6 | 74.8 | 2.5 |
| 10 to 25 | 26,842 | 0.7 | 71.9 | 2.6 |
| 25 to 100 | 5,432 | 0.1 | 69.6 | 2.9 |
| 100 or more | 618 | 0.02 | 66.0 | 2.7 |

*Standard errors are clustered by filer. The top range has only 52 filers and 545 disputes.*

The first range hides some variation. Win rates are 85.5% below 0.8 times the median, 87.6% from 0.8 to 1.25, and 79.8% from 1.25 to 2.

### 5.3 Within-provider estimates

When a provider asks for more than it usually does, for the same service and plan, its win rate hardly changes.

**Table 5. Within-provider association between offer size and winning**
{: #table-5 .table-title}

|  | All line items | Unreported NPIs excluded |
|---|--:|--:|
| Change in win rate per doubling of the offer (points) | -0.47 | -0.29 |
| SE, clustered by filer | 0.26 | 0.25 |
| SE, clustered by dispute | 0.08 | 0.07 |
| Win rate relative to group mean, offer more than twice the usual (points) | -1.82 | -1.39 |
| SE, clustered by filer | 0.38 | 0.34 |
| Line items | 3,252,087 | 2,940,077 |
| Provider, service, and plan groups | 53,045 | 48,967 |

*The offer is measured relative to the regional median provider offer. “More than twice the usual” means a log deviation above 0.69 from the group mean.*

The estimates in the second column are preferred, because the first column treats all providers with an unreported NPI as one provider. They are smaller, and the slope can’t be distinguished from zero when standard errors are clustered by filer. If the offer is measured as a multiple of the QPA instead, the preferred estimate is -0.16 points per doubling (SE 0.23).

### 5.4 Break-even win rates

Observed win rates are far above break-even in every range above the reference.

**Table 6. Observed and break-even provider win rates (%), relative to an offer of 2 to 3 times the QPA**
{: #table-6 .table-title}

| Provider offer (multiple of QPA) | All: observed | All: break-even, no fee | All: break-even, with fee | Medical Evaluators of Texas: observed | Medical Evaluators of Texas: break-even, no fee | Medical Evaluators of Texas: break-even, with fee |
|---|--:|--:|--:|--:|--:|--:|
| 2 to 3 (reference) | 88.8 | 88.8 | 88.8 | 53.7 | 53.7 | 53.7 |
| 3 to 5 | 87.8 | 47.1 | 64.9 | 48.3 | 31.3 | 41.1 |
| 5 to 10 | 85.4 | 23.1 | 40.8 | 56.2 | 15.3 | 25.5 |
| 10 to 25 | 80.9 | 9.6 | 21.0 | 50.3 | 6.6 | 13.5 |
| 25 to 100 | 81.3 | 3.4 | 7.7 | 38.8 | 2.1 | 4.7 |
| 100 or more | 82.5 | 0.8 | 2.0 | 37.8 | 0.5 | 1.2 |

*Calculated from unrounded group medians, including the median plan offer in each range. The Medical Evaluators of Texas columns use July through December.*

Rounding the medians to one decimal and setting the plan’s offer to the QPA changes these rates by at most 1.2 percentage points.

Medical Evaluators of Texas has the lowest overall provider win rate. Its win rate falls from 53.7% at 2 to 3 times the QPA to 37.8% at 100 times or more. This 15.9-point decline has a standard error of 9.6 when clustered by filer, so it is imprecisely estimated. Even there, the observed rate at the highest offers is far above break-even.

### 5.5 Explaining who wins and how much is awarded

The arbitrator does more to explain the winner, and the offer does more to explain the award.

**Table 7. Share of variation explained (R², %)**
{: #table-7 .table-title}

| Model | Provider win | Log of award |
|---|--:|--:|
| Offer only | 0.6 | 61.4 |
| Arbitrator only | 9.7 | 5.1 |
| Controls | 9.0 | 36.9 |
| Controls and offer | 9.0 | 64.0 |
| Controls and arbitrator | 15.7 | 38.6 |
| Controls, offer, and arbitrator | 15.8 | 65.5 |
| *Added by offer, given controls and arbitrator* | *0.02* | *26.9* |
| *Added by arbitrator, given controls and offer* | *6.7* | *1.5* |

Part of the second result is mechanical. When the provider wins, the award equals its offer, and providers win most of the time. The result describes how awards are set under this rule. It isn’t independent evidence that arbitrators respond to the offer.

### 5.6 Differences across arbitrators

Provider win rates range from 50.5% to 99.1% across the 15 arbitrators, and most of this gap remains within comparable cases.

**Table 8. Provider win rate by arbitrator, contested decisions, July to December 2025**
{: #table-8 .table-title}

| Arbitrator | Disputes | Raw win rate (%) | Within-cell mean (%) | Fixed effects (%) | Difference from IPRO (points) | SE |
|---|--:|--:|--:|--:|--:|--:|
| Island Peer Review Organization (IPRO) | 88,562 | 99.1 | 91.4 | 97.3 | — | — |
| Maximus Federal Services | 67,061 | 91.5 | 93.4 | 94.8 | -2.5 | 2.4 |
| MCMC Services | 69,493 | 91.9 | 90.6 | 91.9 | -5.4 | 0.9 |
| Provider Resources | 116,494 | 94.6 | 88.0 | 90.4 | -7.0 | 0.7 |
| EdiPhy Advisors | 59,452 | 91.0 | 89.2 | 90.0 | -7.3 | 2.7 |
| Keystone Peer Review Organization | 24,140 | 84.1 | 87.8 | 86.0 | -11.3 | 2.1 |
| C2C Innovative Solutions | 105,299 | 88.2 | 84.4 | 85.8 | -11.5 | 1.2 |
| iMPROve Health | 54,726 | 86.3 | 86.7 | 85.7 | -11.6 | 3.3 |
| Federal Hearings and Appeals Services | 202,591 | 78.6 | 83.9 | 81.5 | -15.8 | 2.0 |
| National Medical Reviews | 32,428 | 70.6 | 80.1 | 75.2 | -22.1 | 2.4 |
| Network Medical Review | 41,213 | 70.5 | 75.9 | 70.7 | -26.6 | 3.3 |
| Capitol Bridge | 9,621 | 65.5 | 72.6 | 66.8 | -30.6 | 3.1 |
| Livanta | 8,778 | 58.6 | 66.0 | 61.9 | -35.4 | 2.0 |
| ProPeer Resources | 24,950 | 52.1 | 60.6 | 54.8 | -42.4 | 5.3 |
| Medical Evaluators of Texas | 30,341 | 50.5 | 60.4 | 51.9 | -45.4 | 5.0 |

*Raw rates average over disputes. The adjusted columns use line items. Standard errors are clustered by filer.*

The within-cell means run from 93% to 60% and understate the difference, for the reason given in Section 4.5. With fixed effects, the range is 97% to 52%.

### 5.7 The same filer before different arbitrators

HaloMD is the largest filer, with 183,541 contested disputes in the second half of 2025. Its outcomes vary widely by arbitrator, including for comparable cases.

**Table 9. HaloMD’s outcomes by arbitrator, contested decisions, July to December 2025**
{: #table-9 .table-title}

| Arbitrator | Share of disputes (%) | Win rate (%) | Median award (multiple of QPA) | Within-cell mean (%) | Fixed effects (%) |
|---|--:|--:|--:|--:|--:|
| Island Peer Review Organization (IPRO) | 26.5 | 99.7 | 7.2 | 91.9 | 96.2 |
| C2C Innovative Solutions | 18.4 | 85.8 | 5.5 | 83.4 | 82.9 |
| Maximus Federal Services | 9.1 | 93.2 | 7.9 | 100.3 | 99.2 |
| Provider Resources | 8.9 | 91.8 | 8.4 | 89.7 | 90.8 |
| EdiPhy Advisors | 7.6 | 82.6 | 8.2 | 83.5 | 83.3 |
| Federal Hearings and Appeals Services | 5.1 | 79.3 | 6.1 | 91.9 | 88.8 |
| Keystone Peer Review Organization | 4.6 | 82.3 | 5.9 | 86.9 | 81.7 |
| MCMC Services | 4.2 | 88.7 | 6.7 | 94.7 | 91.8 |
| ProPeer Resources | 3.1 | 38.4 | 1.5 | 45.5 | 35.4 |
| Network Medical Review | 3.0 | 71.6 | 5.2 | 78.9 | 73.0 |
| Medical Evaluators of Texas | 2.9 | 30.8 | 1.6 | 48.6 | 39.7 |
| iMPROve Health | 2.8 | 73.3 | 6.6 | 81.5 | 75.3 |
| National Medical Reviews | 2.7 | 61.1 | 3.5 | 74.7 | 67.9 |
| Livanta | 0.7 | 52.5 | 3.0 | 63.3 | 56.1 |
| Capitol Bridge | 0.6 | 60.4 | 4.1 | 73.1 | 66.9 |

*Shares, win rates, and awards are per dispute. The last two columns use 409,797 line items in cells with at least two arbitrators.*

Before IPRO, HaloMD won 99.7% of its disputes. Before Medical Evaluators of Texas it won 30.8%, a raw gap of 69 points. For comparable cases, the gap is 57 points with fixed effects (SE 1.1, clustered by dispute) and 43 points with the within-cell mean. The larger figure is the better estimate.

TeamHealth, the second-largest filer, asks for a median of 2.7 times the QPA, compared with 6.9 for HaloMD. Its win rate also varies by arbitrator, from 99.7% before IPRO to 66.2% before Medical Evaluators of Texas and 49.4% before Network Medical Review. Its median award stays between 1.9 and 2.6 times the QPA before all but Capitol Bridge, where it had only 260 disputes.

### 5.8 Plan offers

Plans offered exactly the QPA for 44.0% of contested line items and won 12.0% of them. They won 16.3% of the rest. Higher offers are associated with only slightly higher plan win rates.

**Table 10. Plan win rate by plan offer**
{: #table-10 .table-title}

| Plan offer (multiple of QPA) | Line items | Plan win rate (%) | Median provider offer |
|---|--:|--:|--:|
| Under 0.8 | 307,224 | 14.6 | 3.77 |
| 0.8 to under 1 | 42,361 | 18.6 | 5.02 |
| Exactly 1 | 1,604,017 | 12.0 | 4.38 |
| Above 1 to 1.25 | 483,963 | 14.4 | 3.49 |
| 1.25 to 1.5 | 400,099 | 17.1 | 4.87 |
| 1.5 to 2 | 245,828 | 16.1 | 4.49 |
| 2 or more | 565,067 | 18.2 | 7.28 |

The same is true within one plan. In UnitedHealthcare’s disputes over level-4 emergency visits (service code 99284), its win rate was 13.0% when it offered less than the QPA, 14.9% at the QPA, 10.7% above 1 and below 1.5, 12.4% from 1.5 to 2.5, and 15.2% at 2.5 or more.

Plans do differ from one another. Cigna’s median offer was 1.25 times the QPA, and it won 21.5% of level-4 and 21.2% of level-5 emergency line items. Aetna offered exactly the QPA about 91% of the time and won 12.5% and 7.5%. These comparisons don’t isolate the effect of the offer, because the two plans may face different providers and argue their cases differently.

### 5.9 Default decisions

Defaults account for 23.1% of decided line items and 19.5% of disputes. Providers won 90.4% of the line items decided by default. This agrees with the 91% of disputes that Rosso and Shen (2026) report for 2025.

Which side defaulted matters. Providers won 99.8% of the 918,032 default line items with only a provider offer reported as a multiple of the QPA. Plans won 88.5% of the 123,413 with only a plan offer.

**Table 11. Default rates by plan, 2025 disputes**
{: #table-11 .table-title}

| Plan (email domain) | Disputes | Decided by default (%) | Provider won by default (%) |
|---|--:|--:|--:|
| Blue Cross Blue Shield of Florida (bcbsfl.com) | 34,039 | 74.2 | 73.3 |
| Centene (centene.com) | 21,484 | 46.8 | 44.7 |
| Blue Cross Blue Shield of Illinois (bcbsil.com) | 32,714 | 42.6 | 41.5 |
| Blue Cross Blue Shield of Texas (bcbstx.com) | 373,648 | 38.6 | 37.4 |
| Cigna (cigna.com) | 78,779 | 17.9 | 15.3 |
| MultiPlan (multiplan.com) | 221,077 | 13.2 | 10.2 |
| Aetna (aetna.com) | 316,766 | 11.6 | 10.6 |
| Anthem (anthem.com) | 167,450 | 11.3 | 8.7 |
| UnitedHealthcare (uhc.com) | 551,055 | 10.3 | 8.2 |

*Selected plan-side domains with more than 15,000 disputes. MultiPlan is a cost-management firm that acts for plans. The last column approximates the rate at which the plan itself failed to participate.*

Default rates are not lower for larger asks. In single-item disputes, they rise from 9.5% for asks under \$500 to 21.7% for asks of \$2,500 to \$10,000, then fall to 12.7% at \$50,000 or more (Table A3).

## 6. Discussion

### 6.1 Interpretation

In the 2025 data, larger offers carry too small a penalty to discipline what providers ask for. Three explanations are consistent with the results, and these data can’t separate them.

1.  **Low benchmarks.** Arbitrators may regard the QPA as well below a reasonable price, so that high multiples still fall closer to their preferred award. The QPA has been contested. In August 2026, the full Fifth Circuit [vacated parts of its methodology](https://www.afslaw.com/perspectives/health-care-counsel-blog/no-more-surprise-medical-bills-fifth-circuit-en-banc-ruling). This explanation is harder to sustain for offers at 100 times the QPA.

2.  **Selection.** Disputes that reach a decision are not a random sample (Priest and Klein, 1984). Providers may make very large requests only when their evidence is strong. The within-provider estimates reduce this concern but don’t remove it, because the evidence can vary across a provider’s own cases.

3.  **Weight on other factors.** Arbitrators may decide mainly on documentation or other nonprice evidence. The size of the arbitrator differences, together with the small explanatory power of the offer, fits this account but doesn’t establish it.

### 6.2 Limitations

- **Association, not causation.** Offers and, often, arbitrators are chosen by the parties. In 2025, the other side didn’t object to the initiating party’s proposed arbitrator in about 71% of disputes, and only about 2% of arbitrators were assigned at random (Rosso and Shen, 2026). The fixed-effects estimates compare similar cases but can’t rule out differences in evidence or case quality.

- **Benchmark in the denominator.** The QPA is set by the plan and appears in the denominator of both the offer and the award. An unusually low QPA raises both multiples. The typical-QPA subsample and Table 4 address this only in part.

- **Awards, not payments.** The files record the selected offer. They don’t show whether or when it was paid.

- **Selected decisions.** Settled, withdrawn, and ineligible disputes are missing.

- **Dependence.** Only 1% of batched disputes had split outcomes, so line items in a batch are not separate decisions. Clustering by filer accounts for this, but a few filers carry much of the weight.

- **Data errors.** Some extreme offers are probably recording errors. The highest ranges should be read with this in mind.

- **Break-even assumptions.** The calculation uses group medians and assumes risk neutrality. It ignores internal costs, repeated dealings, and effects on network contracts.

- **Specification choices.** The analysis was exploratory and was not preregistered.

### 6.3 Conclusion

Final-offer arbitration restrains offers only if extreme offers face a real and growing chance of losing. In federal IDR decisions in 2025, that chance grew little with the offer and stayed far below the level needed to make moderation pay. Random assignment of arbitrators, or data on the evidence submitted, would allow a stronger test of why.

## References

Centers for Medicare & Medicaid Services. (2026). *Federal independent dispute resolution public use files, 2025 Q1–Q4* \[Data set\]. [cms.gov](https://www.cms.gov/nosurprises/policies-and-resources/reports)

Chartock, B., & Whaley, C. (2025). *Arbitration and negotiated prices: Evidence from insurer–doctor disputes*. Working paper, October 31, 2025. [PDF](https://www.tse-fr.eu/sites/default/files/TSE/documents/sem2025/ecopub/chartock.pdf)

Farber, H. S. (1980). An analysis of final-offer arbitration. *Journal of Conflict Resolution, 24*(4), 683–705. [RePEc](https://ideas.repec.org/a/sae/jocore/v24y1980i4p683-705.html)

Gordon, A. S., Cullen, D., Alfrey, B., Cyran, D., Jr., & Bayewitz, A. (2026). Independent dispute resolution outcomes for planned procedures under the No Surprises Act. *Health Affairs Scholar, 4*(10), qxag280. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13714902/)

Klapper, A. M., Dardano, A. N., Risin, M., Florio, T., & Denavea, M. (2026). No Surprises Act independent dispute resolution: A five-gate evidentiary framework for evaluating reform claims. *Cureus, 18*(9), e116646. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13592378/)

Priest, G. L., & Klein, B. (1984). The selection of disputes for litigation. *Journal of Legal Studies, 13*(1), 1–55.

Rosso, R. J., & Shen, W. W. (2026). *No Surprises Act (NSA) independent dispute resolution (IDR) process: Data analysis for 2025* (Report R49534). Congressional Research Service. [Report](https://www.everycrsreport.com/reports/R49534.html)

Stevens, C. M. (1966). Is compulsory arbitration compatible with bargaining? *Industrial Relations, 5*(2), 38–52.

*Texas Medical Association v. United States Department of Health and Human Services*, No. 23-40605 (5th Cir. Aug. 11, 2026) (en banc). [Summary](https://www.afslaw.com/perspectives/health-care-counsel-blog/no-more-surprise-medical-bills-fifth-circuit-en-banc-ruling)

Valtadoros, P. (2026). No Surprises Act arbitrators vary in provider win rates and payments. *Health Affairs Scholar, 4*(10), qxag265. [Article](https://academic.oup.com/healthaffairsscholar/article/4/10/qxag265/8842563)

## Appendix A. Supplementary tables

The small offer penalty is not uniform. It is close to zero before several arbitrators and large before a few, including National Medical Reviews and Livanta.

**Table A1. Provider win rate (%) by arbitrator and provider offer, July to December 2025**
{: #table-a1 .table-title}

| Arbitrator | Under 2 | 2 to 3 | 3 to 5 | 5 to 10 | 10 to 25 | 25 to 100 | 100 or more |
|---|--:|--:|--:|--:|--:|--:|--:|
| C2C Innovative Solutions | 87.0 | 87.4 | 87.9 | 86.9 | 84.4 | 83.2 | 89.4 |
| Capitol Bridge | 66.1 | 54.2 | 48.4 | 55.7 | 67.9 | 73.9 | 77.1 |
| EdiPhy Advisors | 93.1 | 95.4 | 93.3 | 88.5 | 72.0 | 88.3 | 92.6 |
| Federal Hearings and Appeals Services | 80.4 | 83.9 | 80.9 | 77.0 | 73.9 | 71.6 | 69.9 |
| Island Peer Review Organization | 98.9 | 99.4 | 99.3 | 99.5 | 99.4 | 98.4 | 97.4 |
| Keystone Peer Review Organization | 85.6 | 87.5 | 84.6 | 85.1 | 78.3 | 75.0 | 74.2 |
| Livanta | 64.6 | 65.0 | 66.1 | 65.8 | 52.5 | 40.6 | 30.9 |
| MCMC Services | 93.9 | 95.3 | 93.5 | 91.0 | 86.6 | 88.4 | 88.9 |
| Maximus Federal Services | 84.2 | 87.6 | 89.2 | 92.6 | 92.9 | 93.5 | 81.3 |
| Medical Evaluators of Texas | 68.6 | 53.7 | 48.3 | 56.2 | 50.3 | 38.8 | 37.8 |
| National Medical Reviews | 83.5 | 87.2 | 78.5 | 66.4 | 54.5 | 52.5 | 55.8 |
| Network Medical Review | 63.8 | 63.6 | 64.6 | 69.0 | 68.3 | 69.7 | 72.6 |
| ProPeer Resources | 51.4 | 58.7 | 56.9 | 52.7 | 46.7 | 52.1 | 59.9 |
| Provider Resources | 91.5 | 96.6 | 95.9 | 96.3 | 93.3 | 95.5 | 97.2 |
| iMPROve Health | 89.6 | 91.3 | 91.1 | 79.7 | 72.3 | 69.3 | 69.6 |

*Offers are multiples of the QPA. The 100 or more column has between 586 and 9,124 line items per arbitrator.*

**Table A2. Provider win rate (%) by offer within service code, contested single disputes**
{: #table-a2 .table-title}

| Provider offer (multiple of QPA) | 99285, emergency visit, level 5 | 99284, emergency visit, level 4 | 99283, emergency visit, level 3 | 70450, CT head | 74177, CT abdomen and pelvis |
|---|--:|--:|--:|--:|--:|
| Under 1.5 | 85.0 | 83.2 | 83.3 | 90.0 | 78.2 |
| 1.5 to 2 | 91.1 | 90.0 | 84.2 | 87.5 | 76.8 |
| 2 to 3 | 91.1 | 89.8 | 86.8 | 97.2 | 91.5 |
| 3 to 4 | 89.6 | 88.3 | 83.9 | 88.0 | 96.9 |
| 4 to 5 | 88.5 | 86.1 | 83.3 | 95.3 | 91.7 |
| 5 to 7 | 85.0 | 82.3 | 75.2 | 92.2 | 92.8 |
| 7 to 10 | 80.7 | 77.1 | 70.7 | 91.5 | 92.3 |
| 10 to 15 | 79.7 | 79.7 | 75.1 | 82.2 | 90.7 |
| 15 or more | 78.3 | 76.4 | 76.6 | 66.1 | 69.0 |

*Some CT cells are small. For 70450, the 1.5 to 2 range has 40 line items and the 10 to 15 range has 101.*

Within a service code, the decline from 2 to 3 times the QPA to 15 times or more runs from 10 to 31 points. This is steeper than in the pooled data and still far short of break-even.

**Table A3. Default rate by provider ask, single-item disputes**
{: #table-a3 .table-title}

| Provider ask | Line items | Decided by default (%) | Median QPA |
|---|--:|--:|--:|
| Under \$500 | 129,261 | 9.5 | \$93 |
| \$500 to \$1,000 | 337,384 | 12.9 | \$236 |
| \$1,000 to \$2,500 | 307,472 | 19.1 | \$215 |
| \$2,500 to \$10,000 | 354,834 | 21.7 | \$331 |
| \$10,000 to \$50,000 | 128,321 | 15.8 | \$733 |
| \$50,000 or more | 24,012 | 12.7 | \$1,177 |

**Table A4. Provider offers by quarter, contested line items**
{: #table-a4 .table-title}

| Quarter | Line items | Median offer (multiple of QPA) | 90th percentile offer | HaloMD share (%) |
|---|--:|--:|--:|--:|
| 2025 Q1 | 692,623 | 4.46 | 19.59 | 14.4 |
| 2025 Q2 | 980,610 | 4.36 | 18.27 | 14.1 |
| 2025 Q3 | 977,991 | 4.47 | 22.25 | 22.3 |
| 2025 Q4 | 996,432 | 4.98 | 25.77 | 22.8 |

The rise in offers late in the year is not evident within filers. Across 1,956 combinations of filer and service code, the ratio of the fourth-quarter to the first-quarter median offer averages 0.98, weighted by line items.

## Appendix B. Replication

The scripts, their saved outputs, and every table as a CSV file are listed under [Data and code](#data-and-code) below. The README there gives the order in which to run the scripts and the checksums of the CMS files. The scripts use Python with DuckDB, pandas, and SciPy.

| Tables | Scripts |
|---|---|
| 1 | b1, n1_gapfill |
| 2 and 3 | a1, b2, n1_gapfill, n4_cluster_se |
| 4 | b2, n4_cluster_se |
| 5 | b2, n2_within_provider |
| 6 | b5 |
| 7 | b3 |
| 8 and 9 | a3, a4, b4, n3_arbitrator_fe, n6_arbitrator_fe_se |
| 10 | a5, a7, a8 |
| 11 | a5, n5_defaults |
| A1 to A4 | n1_gapfill, a2, a7, b4 |

The two emergency-visit figures in Section 5.1 come from n7_er_10k.
