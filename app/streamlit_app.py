import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats
import numpy as np

# ── Page config ──────────────────────────────────────────────
st.set_page_config(
    page_title="Crypto Sentiment Analysis",
    page_icon="📈",
    layout="wide"
)

# ── Load data ─────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/gold/crypto_sentiment_daily.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()

# ── Sidebar ───────────────────────────────────────────────────
st.sidebar.title("📊 Navigation")
section = st.sidebar.radio("Go to", [
    "🏠 Project Overview",
    "📋 Data Preview",
    "📈 Visual Storytelling",
    "🔬 Hypothesis Testing",
    "💭 Reflection & Limitations"
])

# ══════════════════════════════════════════════════════════════
# SECTION 1 — Project Overview
# ══════════════════════════════════════════════════════════════
if section == "🏠 Project Overview":
    st.title("📈 Crypto Sentiment Analysis Dashboard")
    st.subheader("Bitcoin Returns vs Market Sentiment & Holidays")

    st.markdown("""
    ## 🎯 What is this project?
    This project analyzes **364 days of Bitcoin (BTC) price data** combined with
    **Fear & Greed sentiment scores** and a **US Holiday Calendar** to answer:

    > *Does market sentiment or holiday timing affect Bitcoin returns?*

    ## 📦 Data Sources
    | Source | What it provides |
    |---|---|
    | **Binance API** | Daily BTC closing price and volume |
    | **Alternative.me API** | Daily Fear & Greed sentiment score (0-100) |
    | **US Holiday Calendar** | Public holiday flags joined by date |

    ## 🏗️ Pipeline Architecture
    - 🥉 **Bronze** — Raw JSON snapshots saved from APIs
    - 🥈 **Silver** — Cleaned CSV files, one per source
    - 🥇 **Gold** — Merged analysis-ready dataset with derived columns

    ## 🔑 Key Variables
    | Variable | Type | Description |
    |---|---|---|
    | `btc_daily_return` | Continuous | % change in BTC price day over day |
    | `positive_return` | Binary | True if BTC went up that day |
    | `fear_greed_value` | Continuous | Sentiment score 0-100 |
    | `greed_day` | Binary | True if sentiment was Greed or Extreme Greed |
    | `is_holiday` | Binary | True if US public holiday |
    | `season` | Categorical | Winter, Spring, Summer, Fall |
    """)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Days", len(df))
    col2.metric("Holiday Days", df["is_holiday"].sum())
    col3.metric("Avg BTC Return", f"{df['btc_daily_return'].mean():.2f}%")
    col4.metric("Avg Fear & Greed", f"{df['fear_greed_value'].mean():.0f}")

# ══════════════════════════════════════════════════════════════
# SECTION 2 — Data Preview
# ══════════════════════════════════════════════════════════════
elif section == "📋 Data Preview":
    st.title("📋 Data Preview")

    st.subheader("Sample of Gold Dataset")
    st.dataframe(df.head(20))

    st.subheader("Summary Statistics")
    st.dataframe(df.describe())

    st.subheader("Column Descriptions")
    st.markdown("""
    | Column | Description |
    |---|---|
    | `date` | The date |
    | `btc_close` | Bitcoin closing price in USD |
    | `btc_volume` | Bitcoin trading volume |
    | `fear_greed_value` | Fear & Greed score (0-100) |
    | `fear_greed_label` | Extreme Fear / Fear / Greed / Extreme Greed |
    | `btc_daily_return` | Daily % change in BTC price |
    | `positive_return` | True if BTC went up that day |
    | `greed_day` | True if Greed or Extreme Greed day |
    | `is_holiday` | True if US public holiday |
    | `holiday_name` | Name of holiday or Not a Holiday |
    | `day_of_week` | Monday through Sunday |
    | `is_weekend` | True if Saturday or Sunday |
    | `season` | Winter / Spring / Summer / Fall |
    """)

    st.subheader("Missing Values")
    missing = df.isnull().sum()
    st.dataframe(missing[missing > 0] if missing.sum() > 0
                 else pd.DataFrame({"Status": ["No missing values!"]}))

# ══════════════════════════════════════════════════════════════
# SECTION 3 — Visual Storytelling
# ══════════════════════════════════════════════════════════════
elif section == "📈 Visual Storytelling":
    st.title("📈 Visual Storytelling")

    # Chart 1 — BTC price over time
    st.subheader("1️⃣ Bitcoin Price Over Time")
    fig1 = px.line(df, x="date", y="btc_close",
                   title="Bitcoin Closing Price (USD)",
                   labels={"btc_close": "BTC Price (USD)", "date": "Date"})
    st.plotly_chart(fig1, use_container_width=True)
    st.caption("This chart shows how Bitcoin price changed over time.")

    # Chart 2 — Daily returns over time
    st.subheader("2️⃣ Daily Returns Over Time")
    fig2 = px.line(df, x="date", y="btc_daily_return",
                   title="Bitcoin Daily Return (%)",
                   labels={"btc_daily_return": "Daily Return (%)",
                           "date": "Date"},
                   color_discrete_sequence=["orange"])
    fig2.add_hline(y=0, line_dash="dash", line_color="red",
                   annotation_text="Zero Return")
    st.plotly_chart(fig2, use_container_width=True)
    st.caption("Days above the red line = positive returns. Days below = negative returns.")

    # Chart 3 — Returns by Holiday vs Non-Holiday
    st.subheader("3️⃣ Returns: Holiday vs Non-Holiday Days")
    fig3 = px.box(df, x="is_holiday", y="btc_daily_return",
                  title="BTC Daily Return by Holiday Status",
                  labels={"is_holiday": "Is Holiday?",
                          "btc_daily_return": "Daily Return (%)"},
                  color="is_holiday")
    st.plotly_chart(fig3, use_container_width=True)
    st.caption("This motivates our t-test — do returns differ on holidays?")

    # Chart 4 — Correlation scatter plot
    st.subheader("4️⃣ Fear & Greed vs Daily Return")
    fig4 = px.scatter(df, x="fear_greed_value", y="btc_daily_return",
                      title="Fear & Greed Score vs BTC Daily Return",
                      labels={"fear_greed_value": "Fear & Greed Score",
                              "btc_daily_return": "Daily Return (%)"},
                      trendline="ols",
                      color="greed_day")
    st.plotly_chart(fig4, use_container_width=True)
    st.caption("This motivates our correlation analysis.")

    # Chart 5 — Returns by Season
    st.subheader("5️⃣ Returns by Season")
    fig5 = px.box(df, x="season", y="btc_daily_return",
                  title="BTC Daily Return by Season",
                  labels={"season": "Season",
                          "btc_daily_return": "Daily Return (%)"},
                  color="season",
                  category_orders={"season": ["Winter", "Spring",
                                              "Summer", "Fall"]})
    st.plotly_chart(fig5, use_container_width=True)
    st.caption("This motivates our chi-square analysis across seasons.")

# ══════════════════════════════════════════════════════════════
# SECTION 4 — Hypothesis Testing
# ══════════════════════════════════════════════════════════════
elif section == "🔬 Hypothesis Testing":
    st.title("🔬 Hypothesis Testing")

    test = st.selectbox("Choose a test:", [
        "1️⃣ One-Sample T-Test",
        "2️⃣ Two-Sample T-Test",
        "3️⃣ Chi-Square Test",
        "4️⃣ Variance Comparison (F-Test)",
        "5️⃣ Correlation Analysis"
    ])

    # ── Test 1 ────────────────────────────────────────────────
    if test == "1️⃣ One-Sample T-Test":
        st.subheader("Is the average daily BTC return different from 0%?")

        st.markdown("""
        **Null Hypothesis (H₀):** Average daily BTC return = 0%
        **Alternative Hypothesis (H₁):** Average daily BTC return ≠ 0%
        """)

        returns = df["btc_daily_return"].dropna()
        t_stat, p_value = stats.ttest_1samp(returns, 0)

        col1, col2, col3 = st.columns(3)
        col1.metric("Mean Return", f"{returns.mean():.4f}%")
        col2.metric("T-Statistic", f"{t_stat:.4f}")
        col3.metric("P-Value", f"{p_value:.4f}")

        if p_value < 0.05:
            st.success("✅ Result: We REJECT the null hypothesis! "
                      "BTC return is significantly different from 0%!")
        else:
            st.warning("⚠️ Result: We FAIL TO REJECT the null hypothesis. "
                      "BTC return is not significantly different from 0%.")

        st.markdown("""
        **Plain Language:** This test checks if Bitcoin actually makes money
        on average or just moves randomly around zero.

        **Why this test?** We have one continuous variable (daily return)
        and we're comparing it to a fixed value (0%).

        **Limitation:** Past returns don't guarantee future performance!
        """)

    # ── Test 2 ────────────────────────────────────────────────
    elif test == "2️⃣ Two-Sample T-Test":
        st.subheader("Do BTC returns differ on holidays vs normal days?")

        st.markdown("""
        **Null Hypothesis (H₀):** Mean return is same on holidays and non-holidays
        **Alternative Hypothesis (H₁):** Mean return differs on holidays vs non-holidays
        """)

        holiday_returns = df[df["is_holiday"] == True]["btc_daily_return"].dropna()
        normal_returns = df[df["is_holiday"] == False]["btc_daily_return"].dropna()

        t_stat, p_value = stats.ttest_ind(holiday_returns, normal_returns)

        col1, col2 = st.columns(2)
        col1.metric("Holiday Mean Return", f"{holiday_returns.mean():.4f}%")
        col2.metric("Non-Holiday Mean Return", f"{normal_returns.mean():.4f}%")

        col3, col4 = st.columns(2)
        col3.metric("T-Statistic", f"{t_stat:.4f}")
        col4.metric("P-Value", f"{p_value:.4f}")

        if p_value < 0.05:
            st.success("✅ Result: We REJECT the null hypothesis! "
                      "Returns ARE significantly different on holidays!")
        else:
            st.warning("⚠️ Result: We FAIL TO REJECT the null hypothesis. "
                      "Returns are NOT significantly different on holidays.")

        st.markdown("""
        **Plain Language:** This test checks if Bitcoin behaves differently
        on public holidays compared to regular trading days.

        **Why this test?** We have one continuous variable (return) split
        into two independent groups (holiday vs non-holiday).

        **Limitation:** Only 11 holiday days in our dataset — small sample!
        """)

    # ── Test 3 ────────────────────────────────────────────────
    elif test == "3️⃣ Chi-Square Test":
        st.subheader("Is positive return independent of holiday status?")

        st.markdown("""
        **Null Hypothesis (H₀):** Positive returns are independent of holiday status
        **Alternative Hypothesis (H₁):** Positive returns are associated with holiday status
        """)

        contingency = pd.crosstab(df["positive_return"], df["is_holiday"])
        st.write("Contingency Table:")
        st.dataframe(contingency)

        chi2, p_value, dof, expected = stats.chi2_contingency(contingency)

        col1, col2, col3 = st.columns(3)
        col1.metric("Chi-Square Statistic", f"{chi2:.4f}")
        col2.metric("P-Value", f"{p_value:.4f}")
        col3.metric("Degrees of Freedom", dof)

        if p_value < 0.05:
            st.success("✅ Result: We REJECT the null hypothesis! "
                      "Positive returns ARE associated with holiday status!")
        else:
            st.warning("⚠️ Result: We FAIL TO REJECT the null hypothesis. "
                      "Positive returns are independent of holiday status.")

        st.markdown("""
        **Plain Language:** This test checks if the proportion of positive
        return days is different on holidays vs normal days.

        **Why this test?** Both variables are categorical —
        positive_return (True/False) and is_holiday (True/False).

        **Limitation:** Very few holiday days may affect reliability!
        """)

    # ── Test 4 ────────────────────────────────────────────────
    elif test == "4️⃣ Variance Comparison (F-Test)":
        st.subheader("Is return volatility different on holidays vs normal days?")

        st.markdown("""
        **Null Hypothesis (H₀):** Return variance is same on holidays and non-holidays
        **Alternative Hypothesis (H₁):** Return variance differs on holidays vs non-holidays
        """)

        holiday_returns = df[df["is_holiday"] == True]["btc_daily_return"].dropna()
        normal_returns = df[df["is_holiday"] == False]["btc_daily_return"].dropna()

        f_stat, p_value = stats.levene(holiday_returns, normal_returns)

        col1, col2 = st.columns(2)
        col1.metric("Holiday Variance", f"{holiday_returns.var():.4f}")
        col2.metric("Non-Holiday Variance", f"{normal_returns.var():.4f}")

        col3, col4 = st.columns(2)
        col3.metric("F-Statistic", f"{f_stat:.4f}")
        col4.metric("P-Value", f"{p_value:.4f}")

        if p_value < 0.05:
            st.success("✅ Result: We REJECT the null hypothesis! "
                      "Volatility IS significantly different on holidays!")
        else:
            st.warning("⚠️ Result: We FAIL TO REJECT the null hypothesis. "
                      "Volatility is NOT significantly different on holidays.")

        st.markdown("""
        **Plain Language:** This test checks if Bitcoin is more or less
        volatile on holidays compared to regular days.

        **Why this test?** We use Levene's test which compares the spread
        (variance) of two groups without assuming normal distribution.

        **Limitation:** Only 11 holiday observations — results may not be reliable!
        """)

    # ── Test 5 ────────────────────────────────────────────────
    elif test == "5️⃣ Correlation Analysis":
        st.subheader("Is Fear & Greed score associated with BTC returns?")

        st.markdown("""
        **Null Hypothesis (H₀):** No correlation between Fear & Greed and BTC returns
        **Alternative Hypothesis (H₁):** There is a significant correlation
        """)

        clean = df[["fear_greed_value", "btc_daily_return"]].dropna()
        corr, p_value = stats.spearmanr(
            clean["fear_greed_value"],
            clean["btc_daily_return"]
        )

        col1, col2 = st.columns(2)
        col1.metric("Spearman Correlation", f"{corr:.4f}")
        col2.metric("P-Value", f"{p_value:.4f}")

        if corr > 0:
            direction = "positive"
            meaning = "higher sentiment tends to go with higher returns"
        else:
            direction = "negative"
            meaning = "higher sentiment tends to go with lower returns"

        if p_value < 0.05:
            st.success(f"✅ Result: Significant {direction} correlation! "
                      f"This means {meaning}.")
        else:
            st.warning("⚠️ Result: No significant correlation found.")

        st.markdown("""
        **Plain Language:** This test checks if days when people feel more
        Greedy tend to have higher Bitcoin returns.

        **Why Spearman?** We use Spearman instead of Pearson because our
        data may not follow a perfect linear relationship.

        **Limitation:** Correlation does not mean causation! Sentiment
        may reflect returns rather than cause them.
        """)

# ══════════════════════════════════════════════════════════════
# SECTION 5 — Reflection
# ══════════════════════════════════════════════════════════════
elif section == "💭 Reflection & Limitations":
    st.title("💭 Reflection & Limitations")

    st.markdown("""
    ## ⚠️ Important Assumptions

    ### T-Tests
    - Assumes data is approximately normally distributed
    - Assumes observations are independent of each other
    - Our holiday group only has 11 days — very small sample!

    ### Chi-Square Test
    - Requires categorical variables
    - Needs reasonable expected cell counts (at least 5 per cell)
    - Small holiday sample may violate this assumption

    ### Variance Comparison
    - Levene's test is more robust than F-test for non-normal data
    - Still sensitive to very small group sizes

    ### Correlation Analysis
    - Spearman correlation does not assume linearity
    - Cannot prove causation — only association

    ## 🚧 Limitations of Our Data

    1. **Small holiday sample** — only 11 US holidays in our dataset
       makes holiday-based tests less reliable

    2. **Crypto never closes** — unlike stock markets, Bitcoin trades
       24/7 so holidays may have less impact than expected

    3. **Only US holidays** — Bitcoin is a global market so US holidays
       may not capture all relevant cultural patterns

    4. **One year of data** — 364 days may not be enough to detect
       stable long-term patterns

    5. **Correlation ≠ Causation** — even if sentiment correlates
       with returns, sentiment may simply reflect price movements
       rather than causing them

    ## 💡 What I Would Improve
    - Add more years of data for more holiday observations
    - Include global holidays (not just US)
    - Add trading volume analysis on holidays
    - Compare weekday vs weekend returns more deeply
    """)