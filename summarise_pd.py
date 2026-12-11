import pandas as pd
from pathlib import Path

INPUT_DIR = Path("output")

def read_records(input_dir):
    """Read all CSV files in input_dir into one DataFrame, one row per half-hour (latest file wins)."""
    frames = []                                          # a list of DataFrames, one per file
    for csv_file in sorted(input_dir.glob("*.csv")):     # same as before: oldest first
        frames.append(pd.read_csv(csv_file))             # read one file, add its DataFrame to the list
    df = pd.concat(frames, ignore_index=True)            # stack them all into one DataFrame
    df = df.drop_duplicates(subset="from", keep="last")  # dedup on "from", keeping the newest
    return df



def summarise(records):
    print("Total Rows:", records.shape[0])
    print("Ave Fore:", round(records["forecast"].mean(), 1))
    print("Highest Fore:", records["forecast"].max())
    print("Highest time:", records.loc[records["forecast"].idxmax(), "from"])
    for index, count in records["index"].value_counts().items():
        print(index, count)
    print("No actual read:", records["actual"].isna().sum())
    
    

    

    
    


def main():
    df = read_records(INPUT_DIR)
    summarise(df)
  
    

if __name__ == "__main__":                    # True only when this file is run directly
    main()
