"""
YouTube Trending Videos - Preparation & Analysis
Business question: Which content categories achieve the most engagement
(likes+comments / views), and how fast do they reach the trending list?
"""
import pandas as pd
import json
import numpy as np

COUNTRIES = ['US', 'GB', 'CA', 'DE', 'FR']
MIN_VIDEOS_PER_CATEGORY = 100  # reliability threshold, same spirit as the Olist project

all_rows = []

for country in COUNTRIES:
    df = pd.read_csv(f'{country}videos.csv', encoding='latin1')

    # --- Category name mapping ---
    with open(f'{country}_category_id.json') as f:
        cat_json = json.load(f)
    cat_map = {int(item['id']): item['snippet']['title'] for item in cat_json['items']}
    df['category'] = df['category_id'].map(cat_map).fillna('Unknown')

    # --- Exclude videos with disabled ratings/comments (engagement can't be measured fairly) ---
    before = len(df)
    df = df[(df['ratings_disabled'] == False) & (df['comments_disabled'] == False)]
    excluded_disabled = before - len(df)

    # --- Exclude zero-view rows (can't compute engagement rate) ---
    df = df[df['views'] > 0]

    # --- Parse dates ---
    # trending_date format: YY.DD.MM  (Kaggle's original quirky format)
    df['trending_date_parsed'] = pd.to_datetime(df['trending_date'], format='%y.%d.%m')
    df['publish_date_parsed'] = pd.to_datetime(df['publish_time']).dt.tz_localize(None).dt.normalize()

    # --- Keep only the FIRST trending appearance per video (that's when it "reached" trending) ---
    df = df.sort_values('trending_date_parsed')
    df_first = df.drop_duplicates(subset='video_id', keep='first').copy()

    # --- Days to trend ---
    df_first['days_to_trend'] = (df_first['trending_date_parsed'] - df_first['publish_date_parsed']).dt.days
    # Guard against data artifacts (negative or absurd values e.g. >365 days from a stale publish_time)
    df_first = df_first[(df_first['days_to_trend'] >= 0) & (df_first['days_to_trend'] <= 90)]

    # --- Engagement rate ---
    df_first['engagement_rate'] = (df_first['likes'] + df_first['comment_count']) / df_first['views']
    # Clip extreme outliers (bot-inflated or data-error videos) at the 99th percentile
    cap = df_first['engagement_rate'].quantile(0.99)
    df_first['engagement_rate'] = df_first['engagement_rate'].clip(upper=cap)

    df_first['country'] = country
    all_rows.append(df_first[['video_id', 'title', 'channel_title', 'category', 'country',
                               'views', 'likes', 'dislikes', 'comment_count',
                               'days_to_trend', 'engagement_rate']])

    print(f"{country}: {before} rows -> {len(df_first)} unique first-trending videos "
          f"({excluded_disabled} excluded for disabled ratings/comments)")

combined = pd.concat(all_rows, ignore_index=True)

# Drop rows with an unmapped category (a handful of legacy/deprecated category_ids
# missing from a given country's category JSON) - not a meaningful label to report on
before_unknown = len(combined)
combined = combined[combined['category'] != 'Unknown'].copy()
print(f"Dropped {before_unknown - len(combined)} rows with unmapped 'Unknown' category")

print(f"\nTotal combined videos across {len(COUNTRIES)} countries: {len(combined)}")

# =========================================================
# Output 1: category_engagement_summary.csv
# One row per category, aggregated across all countries
# =========================================================
cat_summary = (
    combined.groupby('category')
    .agg(
        video_count=('video_id', 'count'),
        avg_engagement_rate=('engagement_rate', 'mean'),
        median_engagement_rate=('engagement_rate', 'median'),
        avg_days_to_trend=('days_to_trend', 'mean'),
        avg_views=('views', 'mean'),
        avg_likes=('likes', 'mean'),
        avg_comments=('comment_count', 'mean'),
    )
    .reset_index()
)
cat_summary = cat_summary[cat_summary['video_count'] >= MIN_VIDEOS_PER_CATEGORY].copy()
cat_summary['avg_engagement_rate_pct'] = (cat_summary['avg_engagement_rate'] * 100).round(2)
cat_summary['avg_days_to_trend'] = cat_summary['avg_days_to_trend'].round(1)
cat_summary['avg_views'] = cat_summary['avg_views'].round(0)
cat_summary['avg_likes'] = cat_summary['avg_likes'].round(0)
cat_summary['avg_comments'] = cat_summary['avg_comments'].round(0)
cat_summary = cat_summary.sort_values('avg_engagement_rate_pct', ascending=False)
cat_summary.to_csv('category_engagement_summary.csv', index=False)
print(f"\ncategory_engagement_summary.csv -> {len(cat_summary)} categories (>= {MIN_VIDEOS_PER_CATEGORY} videos)")
print(cat_summary[['category', 'video_count', 'avg_engagement_rate_pct', 'avg_days_to_trend']].to_string(index=False))

# =========================================================
# Output 2: category_country_breakdown.csv
# Category x country, for a country slicer/filter in the dashboards
# =========================================================
cc_summary = (
    combined.groupby(['category', 'country'])
    .agg(
        video_count=('video_id', 'count'),
        avg_engagement_rate=('engagement_rate', 'mean'),
        avg_days_to_trend=('days_to_trend', 'mean'),
    )
    .reset_index()
)
cc_summary = cc_summary[cc_summary['video_count'] >= 20].copy()
cc_summary['avg_engagement_rate_pct'] = (cc_summary['avg_engagement_rate'] * 100).round(2)
cc_summary['avg_days_to_trend'] = cc_summary['avg_days_to_trend'].round(1)
cc_summary = cc_summary[['category', 'country', 'video_count', 'avg_engagement_rate_pct', 'avg_days_to_trend']]
cc_summary.to_csv('category_country_breakdown.csv', index=False)
print(f"\ncategory_country_breakdown.csv -> {len(cc_summary)} rows")

# =========================================================
# Output 3: video_level_dataset.csv (for Power BI - full detail, lets the
# user build their own measures/aggregations on raw data too)
# =========================================================
combined_out = combined.copy()
combined_out['engagement_rate_pct'] = (combined_out['engagement_rate'] * 100).round(3)
combined_out = combined_out.drop(columns=['engagement_rate'])
combined_out.to_csv('video_level_dataset.csv', index=False)
print(f"\nvideo_level_dataset.csv -> {len(combined_out)} rows, {combined_out.shape[1]} columns")

# Quick top-line stats for the README
print("\n=== TOP-LINE STATS ===")
print("Total videos analizados:", len(combined))
top_cat = cat_summary.iloc[0]
bottom_cat = cat_summary.iloc[-1]
print(f"Categoria con mayor engagement: {top_cat['category']} ({top_cat['avg_engagement_rate_pct']}%)")
print(f"Categoria con menor engagement: {bottom_cat['category']} ({bottom_cat['avg_engagement_rate_pct']}%)")
print(f"Promedio general de dias a tendencia: {combined['days_to_trend'].mean():.1f}")
fastest = cat_summary.sort_values('avg_days_to_trend').iloc[0]
slowest = cat_summary.sort_values('avg_days_to_trend').iloc[-1]
print(f"Categoria mas rapida a tendencia: {fastest['category']} ({fastest['avg_days_to_trend']} dias)")
print(f"Categoria mas lenta a tendencia: {slowest['category']} ({slowest['avg_days_to_trend']} dias)")
corr = cat_summary['avg_engagement_rate_pct'].corr(cat_summary['avg_days_to_trend'])
print(f"Correlacion (a nivel categoria) engagement vs dias-a-tendencia: {corr:.3f}")
