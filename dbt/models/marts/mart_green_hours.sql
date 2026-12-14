with hourly as (

    select * from {{ ref('fct_grid_hourly') }}

),

with_parts as (

    select
        extract(month from hour_local)::int   as month,
        extract(hour from hour_local)::int    as hour_of_day,
        demand_mw,
        wind_generation_mw,
        solar_generation_mw
    from hourly

)

select
    month,
    hour_of_day,
    count(*)                                              as hours_in_sample,
    round(avg(demand_mw), 0)                              as avg_demand_mw,
    round(avg(wind_generation_mw), 0)                     as avg_wind_mw,
    round(avg(solar_generation_mw), 0)                    as avg_solar_mw,
    round(
        avg((wind_generation_mw + solar_generation_mw) / nullif(demand_mw, 0)),
        3
    )                                                     as avg_renewable_share
from with_parts
group by month, hour_of_day