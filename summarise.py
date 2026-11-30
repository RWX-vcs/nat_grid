import csv
from pathlib import Path

INPUT_DIR = Path("output")

def read_records(input_dir):
    """Read all CSV files in input_dir and return a list of records."""
    records = []
    for csv_file in input_dir.glob("*.csv"):
        with open(csv_file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            records.extend(reader)
    return records


def summarise(records):
    """Summarise the records and print the results."""
    rows_total = 0
    average_forecast = 0
    highest_forecast = 0
    rows_index_very_low = 0
    rows_index_low = 0
    rows_index_moderate = 0
    rows_index_high = 0
    rows_index_very_high = 0
    rows_zero_actual_reading = 0
    total_forecast = 0
    current_forecast = 0

    for record in records:
        rows_total += 1
        if record["forecast"]:
            total_forecast += float(record["forecast"])
            if float(record["forecast"]) >= highest_forecast:
                highest_forecast = float(record["forecast"])
        if  record["actual"] == '':
            rows_zero_actual_reading += 1         
        if record["index"] == "very_low":
            rows_index_very_low += 1
        elif record["index"] == "low":
            rows_index_low += 1
        elif record["index"] == "moderate":
            rows_index_moderate += 1
        elif record["index"] == "high":
            rows_index_high += 1
        elif record["index"] == "very_high":
            rows_index_very_high += 1
        
    average_forecast = total_forecast / rows_total
    
    print(f"Total rows: {rows_total}")
    print(f"Average forecast: {average_forecast}")
    print(f"Highest forecast: {highest_forecast}")
    print(f"Rows for index = 'very low': {rows_index_very_low}")
    print(f"Rows for index = 'low': {rows_index_low}")
    print(f"Rows for index = 'moderate': {rows_index_moderate}")
    print(f"Rows for index = 'high': {rows_index_high}")
    print(f"Rows for index = 'very high': {rows_index_very_high}")
    print(f"Rows with zero 'actual' reading: {rows_zero_actual_reading}")


def main():
    records = read_records(INPUT_DIR)
    summarise(records)


if __name__ == "__main__":
    main()