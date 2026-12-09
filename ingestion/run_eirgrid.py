from db import get_engine
from download_eirgrid import download, find_latest_file_url
from load_eirgrid import load_to_postgres, read_file


def main():
    url = find_latest_file_url()
    print(f"Latest file on EirGrid: {url}")

    path = download(url)

    df = read_file(path)
    print(f"Read {len(df)} rows from {path.name}")

    new_rows = load_to_postgres(df, get_engine())
    print(f"Inserted {new_rows} new rows into raw.eirgrid_system_data")


if __name__ == "__main__":
    main()