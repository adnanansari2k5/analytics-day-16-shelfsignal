-- One row per size and day. Compare totals with sales per fully stocked day.
SELECT size, sum(sold) AS units_sold,
       sum(opening=0) AS days_unavailable,
       sum(opening>sold) AS full_days,
       round(avg(CASE WHEN opening>sold THEN sold END),2) AS units_per_full_day
FROM shelf
GROUP BY size
ORDER BY units_sold DESC, size;
