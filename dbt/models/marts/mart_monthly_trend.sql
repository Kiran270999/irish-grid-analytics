with hourly as (

    select * from {{ ref('fct_grid_hourly') }}

),

monthly as (

    select
        date_trunc('month', hour_local)::date     as month_start,
        sum(demand_mw) / 1000                     as demand_gwh,
        sum(wind_generation_mw) / 1000            as wind_gwh,
        sum(solar_generation_mw) / 1000           as solar_gwh,
        count(*)                                  as hours_in_month
    from hourly
    group by 1

)

select
    month_start,
    extract(year from month_start)::int                  as year,
    extract(month from month_start)::int                 as month,
    round(demand_gwh, 1)                                 as demand_gwh,
    round(wind_gwh, 1)                                   as wind_gwh,
    round(solar_gwh, 1)                                  as solar_gwh,
    round((wind_gwh + solar_gwh) / nullif(demand_gwh, 0), 3)  as renewable_share,
    hours_in_month
from monthly