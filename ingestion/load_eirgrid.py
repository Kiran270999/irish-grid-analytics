from pathlib import Path

import pandas as pd
from sqlalchemy import text

from db import get_engine

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "raw" / "System-Data-Qtr-Hourly-2026-V10.xlsx"

SPECIAL_NAMES = {
    "DateTime": "reading_ts",
    "AI Oversupply Percentage": "ai_oversupply_pct",
}


def to_snake_case(name):
    if name in SPECIAL_NAMES:
        return SPECIAL_NAMES[name]
    return name.lower().replace(" i/c", "_ic").replace("-", "_").replace(" ", "_")


def read_file(path):
    df = pd.read_excel(path, sheet_name="System Data")
    df = df.loc[:, :"SNSP"]
    df.columns = [to_snake_case(c) for c in df.columns]
    df["source_file"] = path.name
    return df


def load_to_postgres(df, engine):
    columns = ", ".join(df.columns)
    with engine.begin() as conn:
        before = conn.execute(text("SELECT COUNT(*) FROM raw.eirgrid_system_data")).scalar()

        df.to_sql("eirgrid_load_tmp", conn, schema="raw", if_exists="replace",
                  index=False, method="multi", chunksize=1000)

        conn.execute(text(f"""
            INSERT INTO raw.eirgrid_system_data ({columns})
            SELECT {columns} FROM raw.eirgrid_load_tmp
            ON CONFLICT (reading_ts, gmt_offset) DO NOTHING
        """))

        conn.execute(text("DROP TABLE raw.eirgrid_load_tmp"))
        after = conn.execute(text("SELECT COUNT(*) FROM raw.eirgrid_system_data")).scalar()
    return after - before


if __name__ == "__main__":
    df = read_file(DATA_FILE)
    print(f"Read {len(df)} rows from {DATA_FILE.name}")
    engine = get_engine()
    new_rows = load_to_postgres(df, engine)
    print(f"Inserted {new_rows} new rows into raw.eirgrid_system_data")