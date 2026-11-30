import io
import csv
import json
from datetime import datetime
from pathlib import Path

import requests

NAT_GRID_URL = "https://api.carbonintensity.org.uk/intensity/date"
OUTPUT_DIR = Path("output")
RAW_DIR = Path("raw")
FIELDNAMES = ["from", "to", "forecast", "actual", "index"]

def fetch_json(url):
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.text

def save_json(json_text, output_dir, timestamp):
    output_dir.mkdir(exist_ok=True)
    path = output_dir / f"nat_grid_carbon_int_{timestamp}.json"     # uses the value passed in
    with open(path, "w", encoding="utf-8") as f:
        f.write(json_text)
    return path

def json_to_records(json_text):
    parsed = json.loads(json_text)
    records = []
    for item in parsed["data"]:                      # TODO: the key that holds the list
        row = {
            "from": item["from"],
            "to": item["to"],                            # TODO
            "forecast": item["intensity"]["forecast"],
            "actual": item["intensity"]["actual"],                        # TODO: also inside "intensity"
            "index": item["intensity"]["index"],                         # TODO: also inside "intensity"
        }
        records.append(row)
    return records


def save_csv(records, output_dir, timestamp):
    output_dir.mkdir(exist_ok=True)
    path = output_dir / f"nat_grid_carbon_int_{timestamp}.csv"     # uses the value passed in
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(records)

    return path

def main():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_text = fetch_json (NAT_GRID_URL)
    save_json (json_text, RAW_DIR, timestamp)
    records = json_to_records(json_text)
    save_csv (records, OUTPUT_DIR, timestamp)
    print(f"Saved {len(records)} records to {Path}")
    
if __name__ == "__main__":
    main()

