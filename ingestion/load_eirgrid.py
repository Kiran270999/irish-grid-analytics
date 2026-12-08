from pathlib import Path 

import pandas as pd 

PROJECT_ROOT  = Path(__file__).resolve().parent.parent
DATA_FILE =  PROJECT_ROOT/"data"/"raw"/"System-Data-Qtr-Hourly-2026-V10.xlsx"

SPECIAL_NAMES = {
    "Datetime":"reading_ts",
    "AI Oversupply Percentage": "ai_ovesupply_pct",
}

def to_snake_case(name):
    if name in SPECIAL_NAMES:
        return SPECIAL_NAMES[name]
    return name.lower().replace(" i/c", "_ic").replace("-", "_").replace(" ", "_")


def read_file(path):
    df = pd.read_excel(path, sheet_name="System Data", usecols="A:AL")
    df.columns = [to_snake_case(c) for c in df.columns]
    df["source_file"] = path.name
    return df


if __name__ == "__main__":
    df = read_file(DATA_FILE)
    print(df.shape)
    print(df.columns.tolist())
    print(df.head(3))