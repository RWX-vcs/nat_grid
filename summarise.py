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
    
    total_rows = 0                       
    highest_forecast = 0 
    highest_time = None  
    average_forecast = 0
    actual_reading_zero = 0
    total_forecast = 0
    index_counts = {}
    
    for record in records:
            total_rows +=1
            
            if record["forecast"]:
                forecast = float(record["forecast"])
                total_forecast += forecast
                if forecast > highest_forecast:
                    highest_forecast = forecast
                    highest_time = record["from"]
            if record["actual"] == "":
                actual_reading_zero += 1
            
            index_counts[record["index"]] = index_counts.get(record["index"], 0) + 1

    average_forecast = total_forecast / total_rows
        
        
    print(f"Total rows: {total_rows}")
    print(f"Average forecast: {average_forecast:.1f}")   
    print(f"Highest forecast: {highest_forecast}")
    print(f"Highest time: {highest_time}")
    for index, count in index_counts.items():        
        print(f"Rows for index = '{index}': {count}")      
    print(f"Rows with no 'actual' reading: {actual_reading_zero}") 


def main():
    records = read_records(INPUT_DIR)         # returned list of DICTs, stored as records
    summarise(records)                        # same list passed in; inside summarise it's also called records


if __name__ == "__main__":                    # True only when this file is run directly
    main()
