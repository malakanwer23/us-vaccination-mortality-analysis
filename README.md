# US COVID-19 vaccination and mortality, 2020–2023

[![Original scatter plot and coefficient scale. Across 878 observations, higher coverage was associated with lower reported death rates, r = −0.63.](assets/study.svg)](https://www.linkedin.com/feed/update/urn:li:activity:7424827945623527424/)

Our team used **R** to explore US data from Our World in Data. We compared distributions over time, measured the correlation and fitted a simple linear regression. Death rates varied less in the later years.

[Read the 12-page report](https://www.linkedin.com/feed/update/urn:li:activity:7424827945623527424/) · [Open the original plot preview](assets/regression.jpg) · [Review the assumptions](docs/review.md)

## What can the correlation tell us?

**−0.63** describes the direction and strength of the association. It does not mean deaths fell by 63%. These aggregate observations cannot establish causation or estimate individual protection.

One question remains. Would the same pattern appear if we looked at each year separately?

<details>
<summary><strong>Try the comparison with a synthetic example</strong></summary>

These 12 invented observations illustrate why the time window matters. They are separate from the 878 observations in the report.

![Synthetic example showing two time series, a pooled regression and yearly box plots. The overall slope is negative while both groups slope upwards.](assets/teaching-example.svg)

The pooled correlation is −0.85. Within each example year it is +0.94. The reversal occurs because the second group starts with higher coverage and a lower rate. This example does not establish that a reversal occurred in the US data.

</details>

## Run the companion analysis

The [Python companion](explore.py) draws two time series, a scatter plot with a fitted line and yearly box plots. It prints pooled and within-year correlations for groups with at least three observations and variation in both measures.

```sh
python -m pip install -r requirements.txt
python explore.py
```

The default example writes `analysis.png`. To analyze a separate CSV, use one complete row per date with columns `date` (YYYY-MM-DD), `coverage_pct` (0–100) and `death_rate`. Supply the actual rate definition from your source.

```sh
python explore.py observations.csv --units "Deaths per million per day" --output study.png
```

The original R scripts and frozen dataset are unavailable here. This companion was written for the portfolio and has not reproduced the original estimates.

---

[Malak Anwer](https://github.com/malakanwer23) · [Selected projects](https://github.com/malakanwer23/learning-and-credentials#selected-projects)
