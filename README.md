# Crypto Sentiment Data Pipeline

## What is this project?
This project builds a data pipeline that fetches Bitcoin price data 
and Fear & Greed sentiment data from public APIs, cleans them up, 
and merges them into one analysis-ready dataset.

## Data Sources
- **Binance API** — Daily Bitcoin (BTC) price data
- **Alternative.me API** — Daily Fear & Greed sentiment score

## Architecture (Medallion)
This project follows the Bronze → Silver → Gold architecture:

- **Bronze** — Raw API responses saved as JSON files with timestamps
- **Silver** — Cleaned and standardized CSV files, one per source
- **Gold** — Merged, analysis-ready dataset with derived columns

## Project Structure
```
crypto-pipeline/
├── data/
│   ├── bronze/    ← raw JSON snapshots
│   ├── silver/    ← cleaned CSV files
│   └── gold/      ← final merged dataset
├── ingest/        ← scripts that fetch data from APIs
├── transform/     ← scripts that clean and merge data
├── notebooks/     ← optional notebooks
├── requirements.txt
├── .env.example
└── analysis_preview.md
```

## How to Run

### 1. Create and activate virtual environment
```
python -m venv venv
venv\Scripts\activate
```

### 2. Install packages
```
pip install requests pandas
```

### 3. Fetch data (Bronze)
```
python ingest/fetch_btc.py
python ingest/fetch_fear_greed.py
```

### 4. Clean data (Silver)
```
python transform/clean_btc.py
python transform/clean_fear_greed.py
```

### 5. Create Gold dataset
```
python transform/create_gold.py
```

## Gold Dataset Columns
| Column | Description |
|---|---|
| date | The date |
| btc_close | Bitcoin closing price in USD |
| btc_volume | Bitcoin trading volume |
| fear_greed_value | Fear & Greed score (0-100) |
| fear_greed_label | Fear & Greed label (e.g. Greed, Fear) |
| btc_daily_return | Daily % change in BTC price |
| positive_return | True if BTC went up that day |
| greed_day | True if it was a Greed or Extreme Greed day |

## Statistical Questions (Part 2 Preview)
- Is the average daily BTC return different from 0%?
- Do BTC returns differ on Greed days vs Fear days?
- Is the proportion of positive return days higher on Greed days?

## AI Usage
- **AI Tool Used:** Claude (by Anthropic)
- **What it helped with:**
  - Understanding the assignment requirements
  - Writing the API fetching code using requests library
  - Writing pandas transformation code for cleaning data
  - Explaining how to structure the Bronze, Silver, Gold layers
  - Debugging errors during development
- **One thing I had to verify and fix myself:**
  - In clean_fear_greed.py, I got a date parsing error because 
    the timestamp was stored as text instead of a number. 
    I fixed it by adding .astype(int) to convert it to a number 
    first before converting to a date. This was not suggested 
    by AI — I had to understand the error and apply the fix
    
    .## Notes
This project was built as part of a data analytics course.