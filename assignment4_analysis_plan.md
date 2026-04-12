# Assignment 4 — Analysis Plan

## New Data Source Added
**Source:** US Holiday Calendar (Python `holidays` library)
**Why I chose it:** Bitcoin trades 24/7 unlike stock markets. However,
holidays may still affect trader behavior, volume, and sentiment.
This source helps me ask whether holiday timing is associated with
different Bitcoin returns.

**Join Key:** `date` — holidays are joined to the Gold dataset by date
**New Columns Created:**
- `is_holiday` — True if the date is a US public holiday
- `holiday_name` — Name of the holiday or "Not a Holiday"
- `day_of_week` — Day name (Monday through Sunday)
- `is_weekend` — True if Saturday or Sunday
- `season` — Winter, Spring, Summer, or Fall

---

## Data Story
This dashboard explores one central question:

> Does market sentiment or holiday timing affect Bitcoin daily returns?

Starting from Assignment 3's Gold dataset (Bitcoin prices + Fear & Greed
sentiment), I added a US Holiday Calendar to create stronger grouping
variables. The app guides the user from visual patterns to formal
hypothesis tests.

---

## Required Analyses

### 1. One-Sample T-Test
**Question:** Is the average daily BTC return different from 0%?
**Variables:** `btc_daily_return` (continuous)
**Null Hypothesis:** Mean daily return = 0%
**Alternative:** Mean daily return ≠ 0%
**Why appropriate:** One continuous variable compared to a fixed value
**Chart that motivates it:** Daily Returns Over Time line chart

---

### 2. Two-Sample T-Test
**Question:** Do BTC returns differ on holidays vs normal days?
**Variables:** `btc_daily_return` (continuous) + `is_holiday` (binary)
**Null Hypothesis:** Mean return is same on holidays and non-holidays
**Alternative:** Mean return differs between the two groups
**Why appropriate:** One continuous variable split into two independent groups
**Chart that motivates it:** Holiday vs Non-Holiday boxplot

---

### 3. Chi-Square Test of Independence
**Question:** Is positive return independent of holiday status?
**Variables:** `positive_return` (binary) + `is_holiday` (binary)
**Null Hypothesis:** Positive returns are independent of holiday status
**Alternative:** Positive returns are associated with holiday status
**Why appropriate:** Both variables are categorical
**Chart that motivates it:** Holiday vs Non-Holiday boxplot

---

### 4. Variance Comparison (Levene's Test)
**Question:** Is return volatility different on holidays vs normal days?
**Variables:** `btc_daily_return` split by `is_holiday`
**Null Hypothesis:** Return variance is same on holidays and non-holidays
**Alternative:** Return variance differs between the two groups
**Why Levene's test:** More robust than F-test for non-normal data
**Chart that motivates it:** Holiday vs Non-Holiday boxplot

---

### 5. Correlation Analysis (Spearman)
**Question:** Is Fear & Greed score associated with BTC returns?
**Variables:** `fear_greed_value` (continuous) + `btc_daily_return` (continuous)
**Null Hypothesis:** No correlation between Fear & Greed and BTC returns
**Alternative:** Significant correlation exists
**Why Spearman:** Does not assume linear relationship
**Chart that motivates it:** Fear & Greed vs Daily Return scatter plot

---

## Why the Holiday Calendar is a Good Extension
The holiday calendar adds a meaningful categorical variable that:
- Creates a natural grouping for t-tests and variance comparison
- Enables chi-square analysis with categorical variables
- Supports a coherent story about trader behavior patterns
- Is simple to join by date with no missing values