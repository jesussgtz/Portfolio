
-- YouTube Trending Analytics
-- 04 | Category Performance Across Countries

WITH videos AS (
    SELECT *
    FROM read_csv_auto(
        '../data/processed/video_level_dataset.csv',
        header = true
    )
),

category_country AS (
    SELECT
        category,
        country,
        COUNT(*) AS observations,
        COUNT(DISTINCT video_id) AS unique_videos,
        ROUND(AVG(engagement_rate_pct), 3)
            AS avg_engagement_pct,
        ROUND(MEDIAN(engagement_rate_pct), 3)
            AS median_engagement_pct,
        ROUND(AVG(days_to_trend), 3)
            AS avg_days_to_trend

    FROM videos
    GROUP BY category, country
)

SELECT
    *,
    CASE
        WHEN observations < 20 THEN 'Low sample'
        ELSE 'Sufficient sample'
    END AS sample_status

FROM category_country
ORDER BY category, country;

