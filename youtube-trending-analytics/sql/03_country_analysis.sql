
-- YouTube Trending Analytics
-- 03 | Country Performance Analysis

WITH videos AS (
    SELECT *
    FROM read_csv_auto(
        '../data/processed/video_level_dataset.csv',
        header = true
    )
),

country_metrics AS (
    SELECT
        country,
        COUNT(*) AS observations,
        COUNT(DISTINCT video_id) AS unique_videos,

        ROUND(AVG(engagement_rate_pct), 3)
            AS avg_engagement_pct,

        ROUND(MEDIAN(engagement_rate_pct), 3)
            AS median_engagement_pct,

        ROUND(AVG(days_to_trend), 3)
            AS avg_days_to_trend,

        ROUND(MEDIAN(days_to_trend), 3)
            AS median_days_to_trend,

        ROUND(QUANTILE_CONT(days_to_trend, 0.90), 2)
            AS p90_days_to_trend,

        COUNT(*) FILTER (
            WHERE days_to_trend > 7
        ) AS videos_over_7_days

    FROM videos
    GROUP BY country
)

SELECT
    *,
    ROUND(
        100.0 * videos_over_7_days / observations,
        2
    ) AS delayed_trending_pct,

    RANK() OVER (
        ORDER BY avg_engagement_pct DESC
    ) AS engagement_rank

FROM country_metrics
ORDER BY engagement_rank;

