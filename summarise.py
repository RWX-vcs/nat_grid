import csv                                    # standard library: csv.DictReader turns each CSV row into a DICT
from pathlib import Path                      # Path objects: folder/file paths with methods like .glob()

INPUT_DIR = Path("output")                    # relative path to the folder holding the CSV files


def read_records(input_dir):
    """Read all CSV files in input_dir and return one record per half-hour (latest file wins)."""
    rows = {}                                         # DICT: empty. Keys will be "from" times, values whole records
    for csv_file in sorted(input_dir.glob("*.csv")):  # oldest file first, newest last (alphabetical = chronological here)
        with open(csv_file, "r", encoding="utf-8") as f:  # open each file for reading; closed automatically after the block
            reader = csv.DictReader(f)                # reader yields each CSV row as a DICT: {"from": ..., "forecast": ..., ...}
            for record in reader:                     # record = one DICT (one row)
                rows[record["from"]] = record         # DICT ASSIGN: key = this row's "from" time. New key -> added; existing key -> REPLACED (dedup: latest wins)
    return list(rows.values())                        # DICT .values(): just the records, keys dropped; list() turns them into a list


def summarise(records):
    """Summarise the records and print the results."""
    rows_total = 0                            # counter: plain int
    highest_forecast = 0                      # highest value seen so far
    highest_time = None                       # "from" time of the highest value; None = no value yet
    index_counts = {}                         # DICT: empty, created ONCE before the loop. Keys = index values ("low"...), values = counts
    rows_zero_actual_reading = 0              # counter for rows with no actual reading
    total_forecast = 0                        # running total, for the average

    for record in records:                    # record = one DICT (one half-hour row)
        rows_total += 1                       # count every row
        if record["forecast"]:                # DICT LOOKUP: value under key "forecast" (a string); empty string counts as False
            forecast = float(record["forecast"])      # DICT LOOKUP + convert once: string "140" -> number 140.0
            total_forecast += forecast                # use the converted variable
            if forecast > highest_forecast:           # use the converted variable
                highest_forecast = forecast           # new highest value
                highest_time = record["from"]         # DICT LOOKUP: the half-hour this highest value belongs to
        if record["actual"] == "":            # DICT LOOKUP: value under key "actual"; "" means no reading yet
            rows_zero_actual_reading += 1     # count rows with no actual
        index_counts[record["index"]] = index_counts.get(record["index"], 0) + 1  # FIX: moved out of the if above, so EVERY row is counted. DICT COUNTING: .get returns current count (or 0 if key new), +1, store back under the same key

    average_forecast = 0                      # FIX: calculated once, AFTER the loop (was inside it)
    if rows_total > 0:                        # guard against dividing by zero when there are no files
        average_forecast = total_forecast / rows_total

    print(f"Total rows: {rows_total}")
    print(f"Average forecast: {average_forecast:.1f}")      # :.1f = one decimal place
    print(f"Highest forecast: {highest_forecast}")
    print(f"Highest time: {highest_time}")
    for index, count in index_counts.items():               # DICT .items(): each (key, value) pair, e.g. ("low", 20)
        print(f"Rows for index = '{index}': {count}")       # key = index label, value = its count
    print(f"Rows with no 'actual' reading: {rows_zero_actual_reading}")  # FIX: this print line had gone missing


def main():
    records = read_records(INPUT_DIR)         # returned list of DICTs, stored as records
    summarise(records)                        # same list passed in; inside summarise it's also called records


if __name__ == "__main__":                    # True only when this file is run directly
    main()
