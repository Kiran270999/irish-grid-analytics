import sys
from pathlib import Path

import holidays
import pandas as pd
from sqlalchemy import text
from xgboost import XGBRegressor

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT / "ingestion"))

from db import get_engine 

FEATURES = ["hour", "day_of_week", "month", "day_of_year", "is_holiday", "lag_24h", "lag_168h"]
TEST_START = "2026-01-01"


def load_hourly(engine):
    df = pd.read_sql(
        "SELECT hour_utc, hour_local, demand_mw FROM marts.fct_grid_hourly ORDER BY hour_utc",
        engine,
    )
    return df.set_index("hour_utc")


def add_features(df):
    years = sorted(df["hour_local"].dt.year.unique())
    ie_holidays = holidays.Ireland(years=years)

    df["hour"] = df["hour_local"].dt.hour
    df["day_of_week"] = df["hour_local"].dt.dayofweek
    df["month"] = df["hour_local"].dt.month
    df["day_of_year"] = df["hour_local"].dt.dayofyear
    df["is_holiday"] = df["hour_local"].dt.date.map(lambda d: d in ie_holidays).astype(int)
    df["lag_24h"] = df["demand_mw"].shift(24)
    df["lag_168h"] = df["demand_mw"].shift(168)
    return df.dropna(subset=["lag_24h", "lag_168h"])


def mape(actual, forecast):
    return ((actual - forecast).abs() / actual).mean() * 100


def main():
    engine = get_engine()
    df = add_features(load_hourly(engine))

    train = df[df.index < TEST_START]
    test = df[df.index >= TEST_START].copy()

    model = XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=6, random_state=42)
    model.fit(train[FEATURES], train["demand_mw"])

    test["forecast_xgb"] = model.predict(test[FEATURES])
    test["forecast_last_week"] = test["lag_168h"]

    print(f"Model MAPE:    {mape(test['demand_mw'], test['forecast_xgb']):.2f}%")
    print(f"Baseline MAPE: {mape(test['demand_mw'], test['forecast_last_week']):.2f}%")

    out = test[["hour_local", "demand_mw", "forecast_xgb", "forecast_last_week"]].reset_index()
    with engine.begin() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS ml"))
    out.to_sql("demand_forecast", engine, schema="ml", if_exists="replace", index=False)
    print(f"Saved {len(out)} rows to ml.demand_forecast")


if __name__ == "__main__":
    main()