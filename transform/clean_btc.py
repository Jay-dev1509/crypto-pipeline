import json
import pandas as pd
import os
import glob

# Step 1: Find the most recent bronze file
files = glob.glob("data/bronze/binance/*.json")
latest_file = max(files)
print(f"Reading file: {latest_file}")

# Step 2: Open and read the raw JSON file
with open(latest_file, "r") as f:
    raw = json.load(f)

# Step 3: Convert raw data into a table
df = pd.DataFrame(raw, columns=[
    "open_time", "open", "high", "low", "close", "volume",
    "close_time", "quote_asset_volume", "num_trades",
    "taker_buy_base", "taker_buy_quote", "ignore"
])

# Step 4: Keep only the columns we need
df["date"] = pd.to_datetime(df["open_time"], unit="ms").dt.date
df["btc_close"] = df["close"].astype(float)
df["btc_volume"] = df["volume"].astype(float)

# Step 5: Keep only clean columns
silver = df[["date", "btc_close", "btc_volume"]]

# Step 6: Save as CSV
os.makedirs("data/silver", exist_ok=True)
silver.to_csv("data/silver/btc_daily_clean.csv", index=False)

print("Saved data/silver/btc_daily_clean.csv")
print(f"Total rows: {len(silver)}")
print(silver.head())