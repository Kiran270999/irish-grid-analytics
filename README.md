# Irish Grid Analytics

This project looks at Ireland's electricity grid using public data from EirGrid. I built a small data pipeline that downloads the data, stores it in PostgreSQL, cleans and models it with dbt, forecasts next-day electricity demand with XGBoost, and shows the results in a Power BI dashboard.

The data covers January 2024 to October 2026 in 15-minute intervals, about 99,000 readings in total.

![Dashboard overview](docs/images/overview.png)


## Questions

1. When is Ireland's grid at its greenest?
2. Can next-day electricity demand be forecast accurately?
3. When wind generation drops, what fills the gap?
4. Is demand growing faster than renewable generation?


## Findings

When the grid is greenest: wind and solar cover about 52% of demand on winter nights (February, 1 to 5 am) and only about 22% on summer evenings (July, 8 to 11 pm). The evening peak between 7 and 9 pm is the least green part of the day, which is also when demand is highest.

Forecasting demand: the XGBoost model forecasts next-day hourly demand with an average error of 2.85%, compared with 3.90% for a simple "same hour last week" forecast. That makes it about 27% more accurate. Using SHAP, I found that the biggest errors happen on public holidays such as St Patrick's Day, which appear only a few times in the training data.

When the wind drops: in hours where wind covers less than 10% of demand, gas and other plants produce around 2,700 MW, nearly three times what they produce in very windy hours, and Ireland imports around 700 MW from Great Britain. In the windiest hours, Ireland exports power to Great Britain instead. Hours with almost no wind make up about one in five of all hours.

Demand and renewables: comparing January to October each year, demand grew by 2.4% in 2025 and 4.0% in 2026. Solar output grew about 2.5 times and the renewable share went from 34.7% to 38.1%. Even so, the growth in demand is still slightly larger than the growth in renewable output.


## How it works

```
EirGrid files
     |
Python (download and load)
     |
PostgreSQL raw table
     |
dbt staging (clean, UTC time)
     |
dbt marts (hourly table and analysis tables)
     |
     +---- XGBoost forecast (saved back to PostgreSQL)
     |
Power BI dashboard
```


## Dashboard

![Greenest hours](docs/images/greenest_hours.png)

![When the wind drops](docs/images/wind_drops.png)

![Forecast](docs/images/forecast.png)


## Tools used

- Python (pandas, requests, SQLAlchemy)
- PostgreSQL 16 in Docker, with pgAdmin
- dbt (dbt-core 1.12 with the Postgres adapter)
- XGBoost, scikit-learn and SHAP
- Power BI
- Git and GitHub



## Data quality

There are 16 dbt tests that run on every build. They check that every timestamp is unique and present, that each hour is made of exactly four 15-minute readings, and that demand values are within a realistic range.


## Running the project

```bash
git clone https://github.com/Kiran270999/irish-grid-analytics.git
cd irish-grid-analytics

# copy the example settings and set your own passwords
cp .env.example .env

# start PostgreSQL and pgAdmin
docker compose up -d

# set up Python
python -m venv .venv
.venv\Scripts\Activate.ps1          
pip install -r requirements.txt

# load the data
python ingestion/load_history.py
python ingestion/run_eirgrid.py

# build and test the warehouse
cd dbt
dotenv -f ../.env run -- dbt build
```

## Project structure

```
ingestion/     scripts that download and load EirGrid data
sql/init/      database schemas and the raw table
dbt/           staging and mart models, tests and macros
notebooks/     data exploration and the demand forecast
dashboard/     Power BI report
docs/images/   dashboard screenshots
```



## Data source

Supported by EirGrid Group Data (System and Renewable Data Reports, quarter-hourly system data).


## Author

https://www.linkedin.com/in/kiran-shete/