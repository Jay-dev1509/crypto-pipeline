import requests
import json
from datetime import datetime
import os

# Step 1: Create the folder to save our data if it doesn't exist
os.makedirs("data/bronze/binance", exist_ok=True)

# Step 2: Set up the API call
url = "https://api.binance.com/api/v3/klines"
params = {
    "symbol": "BTCUSDT",  # BTC price in US dollars
    "interval": "1d",     # daily data
    "limit": 365          # last 365 days
}

# Step 3: Fetch the data from the internet
print("Fetching Bitcoin data...")
response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()

# Step 4: Save the raw data with a timestamp in the filename
ts = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
filename = f"data/bronze/binance/btc_klines_{ts}.json"

with open(filename, "w") as f:
    json.dump(data, f, indent=2)

print(f"Saved {filename}")
print(f"Total days of data: {len(data)}")