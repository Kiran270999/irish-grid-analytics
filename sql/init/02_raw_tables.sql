-- Creating table
CREATE TABLE IF NOT EXISTS raw.eirgrid_system_data (
    reading_ts                 TIMESTAMP NOT NULL,
    gmt_offset                 SMALLINT  NOT NULL,

    ni_generation              NUMERIC,
    ni_demand                  NUMERIC,
    ni_wind_availability       NUMERIC,
    ni_wind_generation         NUMERIC,
    ni_solar_availability      NUMERIC,
    ni_solar_generation        NUMERIC,
    ni_batteries               NUMERIC,
    moyle_ic                   NUMERIC,
    ni_wind_penetration        NUMERIC,
    ni_solar_penetration       NUMERIC,

    ie_generation              NUMERIC,
    ie_demand                  NUMERIC,
    ie_wind_availability       NUMERIC,
    ie_wind_generation         NUMERIC,
    ie_solar_availability      NUMERIC,
    ie_solar_generation        NUMERIC,
    ie_hydro                   NUMERIC,
    ie_batteries               NUMERIC,
    ewic_ic                    NUMERIC,
    greenlink_ic               NUMERIC,
    ie_wind_penetration        NUMERIC,
    ie_solar_penetration       NUMERIC,

    ai_generation              NUMERIC,
    ai_demand                  NUMERIC,
    ai_wind_availability       NUMERIC,
    ai_wind_generation         NUMERIC,
    ai_solar_availability      NUMERIC,
    ai_solar_generation        NUMERIC,
    ai_hydro                   NUMERIC,
    ai_batteries               NUMERIC,
    inter_jurisdictional_flow  NUMERIC,
    ai_wind_penetration        NUMERIC,
    ai_solar_penetration       NUMERIC,
    ai_oversupply              NUMERIC,
    ai_oversupply_pct          NUMERIC,
    snsp                       NUMERIC,

    source_file                TEXT,
    loaded_at                  TIMESTAMPTZ NOT NULL DEFAULT now(),

    PRIMARY KEY (reading_ts, gmt_offset)
);