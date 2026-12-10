from db import get_engine
from download_eirgrid import download
from load_eirgrid import load_to_postgres, read_file

BASE_URL = "https://cms.eirgrid.ie/sites/default/files/publications/"

HISTORY_FILES = [
    "System-Data-Qtr-Hourly-2024.xlsx",
    "System-Data-Qtr-Hourly-2025-V13.xlsx",
]


def main():
    engine = get_engine()
    for file_name in HISTORY_FILES:
        path = download(BASE_URL + file_name)
        df = read_file(path)
        new_rows = load_to_postgres(df, engine)
        print(f"{file_name}: read {len(df)} rows, inserted {new_rows} new rows")


if __name__ == "__main__":
    main()