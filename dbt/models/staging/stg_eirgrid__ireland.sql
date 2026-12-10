with source as (

    select * from {{ source('eirgrid', 'eirgrid_system_data') }}

),

ireland as (

    select
        reading_ts - gmt_offset * interval '1 hour'  as reading_ts_utc,
        reading_ts                                   as reading_ts_local,
        gmt_offset,

        ie_demand                as demand_mw,
        ie_generation            as generation_mw,
        ie_wind_generation       as wind_generation_mw,
        ie_wind_availability     as wind_availability_mw,
        ie_solar_generation      as solar_generation_mw,
        ie_solar_availability    as solar_availability_mw,
        ie_hydro                 as hydro_mw,
        ie_batteries             as batteries_mw,
        ewic_ic                  as ewic_interconnector_mw,
        greenlink_ic             as greenlink_interconnector_mw,
        ie_wind_penetration      as wind_share,
        ie_solar_penetration     as solar_share,

        source_file,
        loaded_at

    from source

)

select * from ireland