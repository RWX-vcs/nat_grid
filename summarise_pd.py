import csv
import pandas as pd
from pathlib import Path

INPUT_DIR = Path("output")

def read_records(input_dir):
    rows = {}
    df = pd.read_csv(input_dir, index_col=0)
    rows = pd.concat([df])
    df.drop_duplicates(subset=rows, keep='last', inplace=True)    
    return rows



def summarise(records):
    
pass

def main():
    

if __name__ == "__main__":                    # True only when this file is run directly
    main()
