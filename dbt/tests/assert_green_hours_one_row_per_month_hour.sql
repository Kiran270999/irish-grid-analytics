-- Each (month, hour_of_day) pair must appear exactly once.
select
    month,
    hour_of_day,
    count(*) as row_count
from {{ ref('mart_green_hours') }}
group by month, hour_of_day
having count(*) > 1