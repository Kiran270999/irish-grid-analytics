with hourly as (

    select * from {{ ref('fct_grid_hourly') }}

),

banded as (

    select
        least(floor(wind_share * 10) * 10, 70)::int          as wind_band_pct,
        demand_mw,
        wind_generation_mw,
        generation_mw - wind_generation_mw - solar_generation_mw  as other_generation_mw,
        coalesce(ewic_interconnector_mw, 0)
          + coalesce(greenlink_interconnector_mw, 0)          as net_import_mw
    from hourly

)

select
    wind_band_pct,
    count(*)                              as hours,
    round(avg(demand_mw), 0)              as avg_demand_mw,
    round(avg(wind_generation_mw), 0)     as avg_wind_mw,
    round(avg(other_generation_mw), 0)    as avg_other_generation_mw,
    round(avg(net_import_mw), 0)          as avg_net_import_mw
from banded
group by wind_band_pct