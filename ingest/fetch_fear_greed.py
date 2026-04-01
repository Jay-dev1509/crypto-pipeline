import requests
import json
from datetime import datetime
import os

# Step 1: Create the folder to save our data if it doesn't exist
os.makedirs("data/bronze/alternativeme", exist_ok=True)

# Step 2: Set up the API call
url = "https://api.alternative.me/fng/"
params = {
    "limit": 365,      # last 365 days
    "format": "json"   # give us the data in JSON format
}

# Step 3: Fetch the data from the internet
print("Fetching Fear & Greed data...")
response = requests.get(url, params=params)
response.raise_for_status()
data = response.json()

# Step 4: Save the raw data with a timestamp in the filename
ts = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
filename = f"data/bronze/alternativeme/fear_greed_{ts}.json"

with open(filename, "w") as f:
    json.dump(data, f, indent=2)

print(f"Saved {filename}")
print(f"Total days of data: {len(data['data'])}")