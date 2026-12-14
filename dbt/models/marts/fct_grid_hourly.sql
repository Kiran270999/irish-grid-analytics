with readings as (

    select * from {{ ref('stg_eirgrid__ireland') }}

),

hourly as (

    select
        date_trunc('hour', reading_ts_utc)   as hour_utc,

        avg(demand_mw)                       as demand_mw,
        avg(generation_mw)                   as generation_mw,
        avg(wind_generation_mw)              as wind_generation_mw,
        avg(solar_generation_mw)             as solar_generation_mw,
        avg(ewic_interconnector_mw)          as ewic_interconnector_mw,
        avg(greenlink_interconnector_mw)     as greenlink_interconnector_mw,

        count(*)                             as readings_in_hour

    from readings
    group by 1

)

select
    hour_utc,
    hour_utc at time zone 'UTC' at time zone 'Europe/Dublin'   as hour_local,
    demand_mw,
    generation_mw,
    wind_generation_mw,
    solar_generation_mw,
    ewic_interconnector_mw,
    greenlink_interconnector_mw,
    wind_generation_mw / nullif(demand_mw, 0)                  as wind_share,
    readings_in_hour
from hourly