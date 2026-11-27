
-- YouTube Trending Analytics
-- 02 | Category Performance Analysis

WITH videos AS (
    SELECT *
    FROM read_csv_auto(
        '../data/processed/video_level_dataset.csv',
        header = true
    )
),

category_metrics AS (
    SELECT
        category,
        COUNT(*) AS observations,
        COUNT(DISTINCT video_id) AS unique_videos,
        COUNT(DISTINCT country) AS countries_covered,
        ROUND(AVG(engagement_rate_pct), 3) AS avg_engagement_pct,
        ROUND(MEDIAN(engagement_rate_pct), 3) AS median_engagement_pct,
        ROUND(AVG(days_to_trend), 3) AS avg_days_to_trend,
        ROUND(AVG(views), 0) AS avg_views,
        ROUND(AVG(likes), 0) AS avg_likes,
        ROUND(AVG(comment_count), 0) AS avg_comments
    FROM videos
    GROUP BY category
)

SELECT
    *,
    RANK() OVER (
        ORDER BY avg_engagement_pct DESC
    ) AS engagement_rank
FROM category_metrics
WHERE observations >= 100
ORDER BY engagement_rank;

