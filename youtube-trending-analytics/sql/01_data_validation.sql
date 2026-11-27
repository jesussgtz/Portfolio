
-- YouTube Trending Analytics
-- 01 | Data Quality Validation

WITH videos AS (
    SELECT *
  FROM read_csv_auto(
    '../data/processed/video_level_dataset.csv',
    header = true
)
),

validation AS (

    SELECT
        'Total records' AS check_name,
        COUNT(*)::VARCHAR AS result
    FROM videos

    UNION ALL

    SELECT
        'Unique video IDs',
        COUNT(DISTINCT video_id)::VARCHAR
    FROM videos

    UNION ALL

    SELECT
        'Number of countries',
        COUNT(DISTINCT country)::VARCHAR
    FROM videos

    UNION ALL

    SELECT
        'Number of categories',
        COUNT(DISTINCT category)::VARCHAR
    FROM videos

    UNION ALL

    SELECT
        'Missing values in required fields',
        COUNT(*) FILTER (
            WHERE video_id IS NULL
               OR category IS NULL
               OR country IS NULL
               OR views IS NULL
               OR engagement_rate_pct IS NULL
        )::VARCHAR
    FROM videos

    UNION ALL

    SELECT
        'Duplicate video IDs',
        (
            COUNT(*) - COUNT(DISTINCT video_id)
        )::VARCHAR
    FROM videos

    UNION ALL

    SELECT
        'Non-positive views',
        COUNT(*) FILTER (WHERE views <= 0)::VARCHAR
    FROM videos

    UNION ALL

    SELECT
        'Negative engagement rates',
        COUNT(*) FILTER (
            WHERE engagement_rate_pct < 0
        )::VARCHAR
    FROM videos

    UNION ALL

    SELECT
        'Trending delays outside 0-90 days',
        COUNT(*) FILTER (
            WHERE days_to_trend NOT BETWEEN 0 AND 90
        )::VARCHAR
    FROM videos
)

SELECT *
FROM validation
ORDER BY check_name;
