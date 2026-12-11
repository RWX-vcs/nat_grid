import pandas as pd


def summarise(records):
    print("Total Rows:", records.shape[0])
    print("Ave Fore:", round(records["forecast"].mean(), 1))
    print("Highest Fore:", records["forecast"].max())
    print("Highest time:", records.loc[records["forecast"].idxmax(), "from"])
    for index, count in records["index"].value_counts().items():
        print(index, count)
    print("No actual read:", records["actual"].isna().sum())
    
    

    

    
def main():
    pass