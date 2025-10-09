/* Calculates total counts and MoM values for views and minutes for brand_rollup Anisopodal
 * The nested query is required, otherwise the filtering doesn't work. */
SELECT *
FROM (
  SELECT
    month,
    SUM(total_views) AS views,
    SUM(total_minutes) AS minutes,
    ROUND(CAST(SUM(total_views) AS FLOAT) / LAG(SUM(total_views)) OVER (ORDER BY month), 2)-1 AS MoM_views_fraction,
    ROUND(CAST(SUM(total_minutes) AS FLOAT) / LAG(SUM(total_minutes)) OVER (ORDER BY month), 2)-1 AS MoM_minutes_fraction
  FROM 'youtube_filtered.csv'
  WHERE brand_rollup = 'Anisopodal'
  -- or, to query for a specific channel:
  -- WHERE channel_name = 'Avatar: The Last Airbender'
  -- to escape single quotes, use two single quotes:
  -- WHERE channel_name = 'Blue''s Clues & You!'
  GROUP BY month
) aggregated_data
WHERE month = '2025-01-01';
