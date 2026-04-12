# Assignment 4 — Reflection

## What Worked Well

### Pipeline Extension
Adding the US Holiday Calendar was straightforward because the
`holidays` Python library made it easy to check any date against
a list of public holidays. Joining by date worked perfectly with
no missing values.

### Streamlit App
Building the Streamlit app was easier than expected. The navigation
sidebar made it simple to organize the app into clear sections.
Plotly charts looked great and were interactive out of the box.

### Statistical Tests
Having clear grouping variables like `is_holiday` and `greed_day`
made it easy to set up the t-tests and chi-square analysis. The
scipy library handled all the calculations correctly.

---

## What Was Difficult

### Small Holiday Sample
The biggest challenge was that our dataset only contains 11 US
holiday days. This makes holiday-based statistical tests less
reliable because small samples can produce misleading results.
The chi-square test in particular requires at least 5 expected
observations per cell which is hard to satisfy with only 11 holidays.

### Crypto Never Closes
Unlike stock markets, Bitcoin trades 24/7. This means holidays
may have less impact on crypto than they would on traditional
markets. This made it harder to justify the holiday extension
compared to a stock market project.

### Installing Dependencies
During development I encountered a ModuleNotFoundError for
statsmodels which was required by Plotly's trendline feature.
I fixed this by installing the missing package with pip.

---

## Hardest Assumptions to Defend

### Normality Assumption for T-Tests
T-tests assume the data is approximately normally distributed.
Bitcoin returns are known to have fat tails — meaning extreme
values happen more often than a normal distribution would predict.
This makes the normality assumption hard to fully defend.

### Independence Assumption
T-tests also assume observations are independent. However daily
Bitcoin returns may not be fully independent — a big drop one day
can affect the next day's trading behavior.

### Chi-Square Expected Cell Counts
With only 11 holiday days, the expected cell counts in our
chi-square test may be too small to produce reliable results.
A warning about this is included in the app.

---

## What I Would Improve

### More Data
I would add more years of Bitcoin data to get more holiday
observations. With 3-5 years of data, we would have 30-50
holiday days instead of 11, making the statistical tests
much more reliable.

### Global Holidays
Bitcoin is a global market. I would add holidays from major
crypto markets like Japan, South Korea, and Europe to get a
more complete picture of how holidays affect trading behavior.

### More Statistical Tests
I would add a paired t-test comparing Bitcoin returns in the
week before vs the week after major holidays to see if there
is a consistent pattern around holiday periods.

### Better Visualizations
I would add an interactive calendar heatmap showing returns
by day of year, making it easy to spot holiday patterns
visually without running formal tests.

### Deployment
I would deploy the Streamlit app to Streamlit Community Cloud
so anyone can access it without running it locally. This would
make it easier to share with professors and classmates.

---

## Key Takeaway
This project showed that building a data pipeline is just the
beginning. The real challenge is asking the right questions,
choosing appropriate tests, and being honest about what the
results do and do not tell us. Statistical significance does
not automatically mean practical importance — and with a small
holiday sample like ours, even significant results should be
interpreted with caution.