import json
import pandas as pd
import os
import glob

# Step 1: Find the most recent bronze file
files = glob.glob("data/bronze/alternativeme/*.json")
latest_file = max(files)
print(f"Reading file: {latest_file}")

# Step 2: Open and read the raw JSON file
with open(latest_file, "r") as f:
    raw = json.load(f)

# Step 3: Convert raw data into a table
df = pd.DataFrame(raw["data"])

# Step 4: Clean the columns
df["date"] = pd.to_datetime(df["timestamp"].astype(int), unit="s").dt.date
df["fear_greed_value"] = df["value"].astype(int)
df["fear_greed_label"] = df["value_classification"]

# Step 5: Keep only clean columns
silver = df[["date", "fear_greed_value", "fear_greed_label"]]

# Step 6: Save as CSV
os.makedirs("data/silver", exist_ok=True)
silver.to_csv("data/silver/fear_greed_clean.csv", index=False)

print("Saved data/silver/fear_greed_clean.csv")
print(f"Total rows: {len(silver)}")
print(silver.head())