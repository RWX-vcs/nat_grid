"""Fetch today's GB carbon intensity data, save the raw JSON, and write a flattened CSV."""
# ^ Module docstring: describes what the whole file does. Shown by help() and in VS Code hovers.

# ---------------------------------------------------------------------------
# Imports: standard library first, then third-party (PEP 8 convention)
# ---------------------------------------------------------------------------

import csv
# Standard library module for reading and writing CSV files. We use csv.DictWriter.

import json
# Standard library module for JSON. We use json.loads() to turn JSON text into dicts/lists.

from datetime import datetime
# Imports just the datetime class from the datetime module, so we can write datetime.now().

from pathlib import Path
# Path represents a file or folder path as an object, with methods like .mkdir() and the / operator.

import requests
# Third-party library (installed with pip into .venv) for making HTTP requests.


# ---------------------------------------------------------------------------
# Constants: UPPERCASE names = values that never change while the script runs
# ---------------------------------------------------------------------------

NAT_GRID_URL = "https://api.carbonintensity.org.uk/intensity/date"
# The API endpoint returning today's half-hourly carbon intensity data. No key needed.

OUTPUT_DIR = Path("output")
# Relative path: an "output" folder inside the project. Holds the finished CSV files.

RAW_DIR = Path("raw")
# Relative path: a "raw" folder inside the project. Holds the untouched API responses.

FIELDNAMES = ["from", "to", "forecast", "actual", "index"]
# The CSV column names, in order. Each flattened record must use exactly these keys.


# ---------------------------------------------------------------------------
# Step 1: fetch
# ---------------------------------------------------------------------------

def fetch_json(url):
    # Defines a function taking one parameter. Inside, the URL passed in is called url.
    """Download the JSON from url and return it as text."""

    response = requests.get(url, timeout=30)
    # Sends an HTTP GET request. Returns a Response object. Gives up after 30 seconds.

    response.raise_for_status()
    # Raises an HTTPError if the status code is 4xx or 5xx; does nothing on success.

    return response.text
    # Hands back the response body as one string (the raw JSON text).


# ---------------------------------------------------------------------------
# Step 2: save the raw response
# ---------------------------------------------------------------------------

def save_raw_json(json_text, output_dir, timestamp):
    # Three parameters: the text to save, the folder to save into, and the shared timestamp.
    """Write the raw JSON text to a timestamped file and return its path."""

    output_dir.mkdir(exist_ok=True)
    # Creates the folder if it doesn't exist. exist_ok=True means no error if it already does.

    path = output_dir / f"nat_grid_carbon_int_{timestamp}.json"
    # Builds the file path. pathlib's / joins folder and filename; the f-string inserts the timestamp.

    with open(path, "w", encoding="utf-8") as f:
        # Opens the file for writing ("w" replaces any existing file). The file object is named f.
        # The with block closes the file automatically when it ends, even if an error occurs.

        f.write(json_text)
        # Writes the JSON text into the file exactly as received.

    return path
    # Back outside the with block (file now closed). Returns where the file was saved.


# ---------------------------------------------------------------------------
# Step 3: flatten
# ---------------------------------------------------------------------------

def json_to_records(json_text):
    # One parameter: the raw JSON text.
    """Parse the JSON and flatten each half-hour period into a single-level dict."""

    parsed = json.loads(json_text)
    # Parses the JSON string into Python objects: here, a dict with one key, "data".

    records = []
    # Creates an empty list to collect the flattened rows.

    for item in parsed["data"]:
        # parsed["data"] is the list of half-hour periods. Each pass, item is one period (a dict).

        row = {
            # Builds a NEW, flat dict for this period, with exactly the keys in FIELDNAMES.

            "from": item["from"],
            # Start time of the half-hour: top level of item, so one lookup.

            "to": item["to"],
            # End time of the half-hour: also top level.

            "forecast": item["intensity"]["forecast"],
            # Nested: item["intensity"] is a dict, and ["forecast"] looks inside it.

            "actual": item["intensity"]["actual"],
            # Nested. None (JSON null) for half-hours that haven't happened yet.

            "index": item["intensity"]["index"],
            # Nested. A text rating such as "low", "moderate" or "high".
        }

        records.append(row)
        # Adds this flat dict to the list. Indented under the for, so it runs once per period.

    return records
    # After the loop has finished: hands back the full list of flat dicts.


# ---------------------------------------------------------------------------
# Step 4: write the CSV
# ---------------------------------------------------------------------------

def save_csv(records, output_dir, timestamp):
    # Three parameters: the flattened rows, the folder, and the shared timestamp.
    """Write the records to a timestamped CSV file and return its path."""

    output_dir.mkdir(exist_ok=True)
    # Creates the output folder if needed.

    path = output_dir / f"nat_grid_carbon_int_{timestamp}.csv"
    # Same timestamp as the raw file, so the two can be matched later.

    with open(path, "w", encoding="utf-8", newline="") as f:
        # newline="" stops Windows adding a blank line between every CSV row.

        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        # Creates a writer that turns dicts into CSV rows, with columns in FIELDNAMES order.

        writer.writeheader()
        # Writes the first line: the column names.

        writer.writerows(records)
        # Writes every dict in the list as a row. Loops internally, so no for loop needed.

    return path
    # Returns where the CSV was saved.


# ---------------------------------------------------------------------------
# Orchestration
# ---------------------------------------------------------------------------

def main():
    # Coordinates the pipeline: calls each step in order and passes data between them.
    """Run the pipeline: fetch, save raw, flatten, save CSV."""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # Gets the current date/time once and formats it as text, e.g. "20261130_151500".

    json_text = fetch_json(NAT_GRID_URL)
    # Calls fetch_json with the URL. The returned JSON string is stored in json_text.

    save_raw_json(json_text, RAW_DIR, timestamp)
    # Saves the untouched response. Return value not needed, so not assigned.

    records = json_to_records(json_text)
    # Flattens the JSON. The returned list of dicts is stored in records.

    path = save_csv(records, OUTPUT_DIR, timestamp)
    # Writes the CSV. Captures the returned path so we can report it.

    print(f"Saved {len(records)} records to {path}")
    # Reports how many rows were written and where. len() counts items in the list.


if __name__ == "__main__":
    # True only when this file is run directly, not when it's imported by another file.

    main()
    # Starts the pipeline. Without this line, the script would define everything and do nothing.