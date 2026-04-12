# Crypto Sentiment Data Pipeline

## What is this project?
This project builds a complete data pipeline and interactive 
analysis app that fetches Bitcoin price data and Fear & Greed 
sentiment data from public APIs, cleans them up, merges them 
with a US Holiday Calendar, and presents interactive statistical 
analysis through a Streamlit dashboard.

## Data Sources
- **Binance API** — Daily Bitcoin (BTC) price data
- **Alternative.me API** — Daily Fear & Greed sentiment score
- **US Holiday Calendar** — Public holidays joined by date

## Architecture (Medallion)
This project follows the Bronze → Silver → Gold architecture:

- **Bronze** — Raw API responses saved as JSON files with timestamps
- **Silver** — Cleaned and standardized CSV files, one per source
- **Gold** — Merged, analysis-ready dataset with derived columns

- ## Project Structure
- 
crypto-pipeline/
├── app/
│   └── streamlit_app.py   ← Interactive Streamlit dashboard
├── data/
│   ├── bronze/            ← raw JSON snapshots
│   ├── silver/            ← cleaned CSV files
│   └── gold/              ← final merged dataset
├── ingest/                ← scripts that fetch data from APIs
├── transform/             ← scripts that clean and merge data
├── notebooks/             ← optional notebooks
├── requirements.txt
├── .env.example
├── analysis_preview.md
├── assignment4_analysis_plan.md
└── assignment4_reflection.md

## How to Run

### 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

### 2. Install packages
pip install -r requirements.txt

### 3. Fetch data (Bronze)
python ingest/fetch_btc.py
python ingest/fetch_fear_greed.py

### 4. Clean data (Silver)
python transform/clean_btc.py
python transform/clean_fear_greed.py

### 5. Create Gold dataset
python transform/create_gold.py

### 6. Add Holiday data
python transform/add_holidays.py

### 7. Run Streamlit App
streamlit run app/streamlit_app.py

## Gold Dataset Columns
| Column | Description |
|---|---|
| date | The date |
| btc_close | Bitcoin closing price in USD |
| btc_volume | Bitcoin trading volume |
| fear_greed_value | Fear & Greed score (0-100) |
| fear_greed_label | Fear & Greed label |
| btc_daily_return | Daily % change in BTC price |
| positive_return | True if BTC went up that day |
| greed_day | True if Greed or Extreme Greed day |
| is_holiday | True if US public holiday |
| holiday_name | Name of holiday or Not a Holiday |
| day_of_week | Monday through Sunday |
| is_weekend | True if Saturday or Sunday |
| season | Winter / Spring / Summer / Fall |

## Streamlit App Sections
1. **Project Overview** — Data story and key metrics
2. **Data Preview** — Sample data and summary statistics
3. **Visual Storytelling** — 5 interactive charts
4. **Hypothesis Testing** — 5 statistical tests with results
5. **Reflection & Limitations** — Assumptions and limitations

 ## Statistical Tests
| Test | Question |
|---|---|
| One-sample t-test | Is avg BTC return different from 0%? |
| Two-sample t-test | Do returns differ on holidays vs normal days? |
| Chi-square test | Is positive return independent of holiday status? |
| Variance comparison | Is volatility different on holidays? |
| Correlation analysis | Is Fear & Greed associated with returns? |

## AI Usage
- **AI Tool Used:** Claude (by Anthropic)
- **What it helped with:**
  - Understanding assignment requirements
  - Writing API fetching code
  - Writing pandas transformation code
  - Building the Streamlit app structure
  - Writing statistical test code
- **One thing I had to verify and fix myself:**
  - Got a ModuleNotFoundError for statsmodels when running
    the Streamlit app. Fixed it by installing the missing 
    package with pip install statsmodels.

    ## Status
Assignment 3 and Assignment 4 are both complete!
