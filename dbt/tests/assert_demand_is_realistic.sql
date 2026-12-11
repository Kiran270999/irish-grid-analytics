-- Ireland's demand should always be between 1,000 and 10,000 MW.
-- Any row returned here is a failure.
select
    reading_ts_utc,
    demand_mw
from {{ ref('stg_eirgrid__ireland') }}
where demand_mw < 1000
   or demand_mw > 10000