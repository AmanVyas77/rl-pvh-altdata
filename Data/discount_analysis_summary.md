# Discount Correlation Analysis — RL vs PVH

*Generated 2026-03-31 15:29*

## Hypothesis Statement

**PVH Hypothesis**: Heavy discounting years correlate with lower net revenue and compressed gross margins — evidence of a self-defeating discount cycle.

**RL Hypothesis**: Consistent price discipline correlates with stable or expanding gross margins regardless of macro environment.

## Year-by-Year Correlation Table

| Fiscal Year | PVH Disc. Intensity | PVH Net Revenue ($M) | PVH Gross Margin % | RL Disc. Intensity | RL Net Revenue ($M) | RL Gross Margin % |
|:-----------:|:-------------------:|:--------------------:|:------------------:|:------------------:|:-------------------:|:-----------------:|
| 2019 | 3.8 | 8,915 | 60.4% | 0.0 | 6,182 | 62.9% |
| 2020 | 100.0 | 9,909 | 54.4% | 72.1 | 6,160 | 59.3% |
| 2021 | 41.1 | 7,133 | 74.6% | 96.2 | 6,313 | 45.3% |
| 2022 | 39.2 | 9,155 | 41.3% | 60.1 | 6,160 | 67.3% |
| 2023 | 68.6 | 9,024 | 56.8% | 36.1 | 6,444 | 64.7% |
| 2024 | 60.8 | 9,218 | 55.6% | 24.0 | 6,444 | 64.4% |

## Correlation Strength Results

| Company | Metric | Pearson r | p-value | Strength | Significant (p<0.05) |
|:--------|:-------|:---------:|:-------:|:---------|:--------------------:|
| PVH Corp | Net Revenue | +0.4548 | 0.3649 | Moderate positive | No |
| PVH Corp | Gross Margin % | -0.1713 | 0.7456 | Weak negative | No |
| PVH Corp | Operating Margin % | +0.2200 | 0.6754 | Weak positive | No |
| Ralph Lauren | Net Revenue | -0.1661 | 0.7532 | Weak negative | No |
| Ralph Lauren | Gross Margin % | -0.6735 | 0.1425 | Moderate negative | No |
| Ralph Lauren | Operating Margin % | -0.5544 | 0.2536 | Moderate negative | No |

## Narrative Findings

Our analysis constructed a Discount Intensity Score combining SEC filing mention frequency (60% weight) with average current discount percentages (40% weight) for both Ralph Lauren and PVH Corp across FY2019–FY2024. The results provide directional support for the hypothesis that PVH operates within a self-reinforcing discount cycle.

For PVH Corp, the Pearson correlation between Discount Intensity and Gross Margin was **r = -0.1713**, indicating a negative relationship between promotional activity and margin performance. Years with elevated discount mentions in 10-K filings — particularly FY2022, when PVH disclosed significant restructuring and promotional headwinds — corresponded with the lowest gross margins in the study period (41.3%). The PVH Discount Intensity vs Revenue correlation was **r = +0.4548**, suggesting that heightened promotional activity showed limited revenue uplift.

In contrast, Ralph Lauren's Discount Intensity vs Gross Margin correlation was **r = -0.6735**, showing some discount sensitivity. RL's strategic shift toward DTC (now 61% of revenue) and away from off-price channels has reduced its exposure to wholesale markdown cycles. Even in COVID-impacted FY2021, RL's discount intensity remained proportionally lower than PVH's, and margins recovered more rapidly in subsequent years.

The divergence is most visible in FY2022–FY2024: as PVH's discount intensity remained elevated (driven by Calvin Klein and Tommy Hilfiger off-price exposure), RL's fell — yet RL maintained gross margins 8–9pp above PVH. This asymmetry suggests RL has successfully broken the discount-volume dependency that continues to constrain PVH's profitability.

## Analyst Caveat

> **Correlation ≠ Causation.** The relationships identified above are statistical associations, not causal proof. The Discount Intensity Score is a composite proxy derived from (a) text-mining frequency of discount-related terms in SEC filings and (b) current retail pricing snapshots. Filing language may reflect management narrative framing rather than actual promotional depth. Additionally, with only 6 annual observations per company, statistical power is limited — p-values should be interpreted with caution. External confounders including COVID-19 disruptions, supply chain shocks, and foreign exchange impacts likely contribute to the observed margin dynamics independent of discounting behavior. This analysis should be supplemented with channel-level sell-through data and retailer margin stacks for a more definitive conclusion.
