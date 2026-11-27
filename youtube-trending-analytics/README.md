# YouTube Trending Analytics
## Content Engagement & Trending Performance Across Five Markets

This project analyzes historical YouTube Trending data from the United States, Great Britain, Canada, Germany, and France, covering 2017–2018. It explores engagement patterns by content category and market, and examines how long videos took to appear in the trending dataset.

> **Scope:** These are historical observations from 2017–2018. The analysis does not establish how YouTube's current recommendation or trending systems work.

## Data source and attribution

The historical trending-video data used in this project comes from **[Trending YouTube Video Statistics](https://www.kaggle.com/datasets/datasnaek/youtube-new)**, published on Kaggle by **datasnaek**. The dataset was collected using the YouTube API and contains daily trending-video records for multiple regions, including the five markets analyzed here: US, GB, CA, DE, and FR.

**Dataset license:** CC0: Public Domain, as identified in the Kaggle dataset metadata.

This project uses prepared and transformed data for educational and analytical purposes. The original raw CSV and JSON files are not redistributed in this repository. Please consult the Kaggle dataset page for its source description, metadata, and license information.

## Business questions

1. Which content categories show higher average engagement?
2. How do engagement and time-to-trending differ across the five markets?
3. How does category performance vary by country?
4. Is category-level average engagement associated with category-level average time-to-trending?

## Dataset overview

The prepared detailed dataset contains **90,937 video-country observations**, **76,387 globally distinct video IDs**, **5 countries**, **17 categories**, and **11 columns**.

The grain is one row per video-country observation. A video may appear in multiple countries, so the observation count is not the same as the number of globally unique videos.

- Average engagement rate: **4.68%**
- Average time-to-trending: **1.35 days**
- Countries: US, GB, CA, DE, FR
- Period: 2017–2018

## Key findings

- **Music:** 7.30% average engagement.
- **Pets & Animals:** 7.24% average engagement.
- **Gaming:** 6.96% average engagement.

- **Shows:** 0.90% average engagement (lower end of the included categories).
- **Sports:** 3.01% average engagement (lower end of the included categories).
- **News & Politics:** 3.39% average engagement (lower end of the included categories).

### Country comparison

| Country | Observations | Distinct video IDs | Avg. engagement | Avg. days to trend |
|---|---:|---:|---:|---:|
| CA | 23,828 | 23,828 | 4.08% | 1.17 |
| DE | 28,331 | 28,331 | 4.69% | 1.19 |
| FR | 29,477 | 29,477 | 5.10% | 1.21 |
| GB | 3,143 | 3,143 | 5.24% | 3.63 |
| US | 6,158 | 6,158 | 4.67% | 2.27 |


### Correlation and interpretation

The correlation between category-level average engagement and category-level average days-to-trending is **0.59** across categories with at least 100 observations. The corresponding video-level correlation is **-0.08**.

These statistics describe different levels of aggregation and should not be conflated. Neither establishes causation. The category-level relationship does not mean that an individual video receives more engagement because it takes longer to trend.

## Project deliverables

### Power BI report

`power-bi/YouTube_Trending_Analytics.pbix`

The report contains three pages:
- **Executive Overview:** headline KPIs and comparisons by category and country.
- **Country Performance:** country selector, category comparisons, and category-country engagement matrix.
- **Category Insights:** category-level engagement, time-to-trending, and scatter plot.

### Interactive HTML dashboard

`dashboard/YouTube_Trending_Analytics_Dashboard.html`

The HTML dashboard mirrors the three-page analytical structure and includes interactive country filtering. It is designed to open locally in a modern browser.

### Python and SQL

- `notebooks/01_exploratory_analysis.ipynb` — exploratory analysis notebook.
- `scripts/01_prepare_and_analyze.py` — dataset preparation and summary generation.
- `scripts/01_validate_dataset.py` — data quality validation.
- `sql/` — PostgreSQL queries for validation, category analysis, country analysis, and category-country analysis.

### Visual outputs

The `visuals/` folder contains exploratory charts, including category engagement, country delays, engagement distributions, outlier impact, heatmap, and sample-size visualizations.

## Data files

| File | Description |
|---|---|
| `data/processed/video_level_dataset.csv` | Detailed prepared video-country dataset |
| `data/processed/video_level_clean.csv` | Additional cleaned video-level dataset |
| `data/processed/category_engagement_summary.csv` | Category summary |
| `data/processed/category_country_breakdown.csv` | Category-country summary |
| `data/processed/category_country_analysis.csv` | Category-country analytical export |
| `data/processed/country_analysis.csv` | Country-level analytical export |
| `data/processed/category_pairwise_tests.csv` | Pairwise category test results |
| `data/processed/video_level_dunn_clean.csv` | Cleaned Dunn test output |
| `data/processed/video_level_dunn_results.csv` | Dunn test results |

The accompanying `data_quality_report.txt` records the validation results for the prepared dataset. Project instructions are not included in this public repository.

## Methodology notes

The preparation workflow maps category IDs, removes records where ratings/comments are disabled and zero-view rows, keeps each video's first trending appearance within each country, calculates days from publication to first trending appearance, filters invalid or extreme date intervals, calculates engagement, and caps extreme engagement values at the 99th percentile within each country.

Category summaries use a minimum of 100 observations. Category-country summaries use a minimum of 20 observations. Combinations below the threshold should be treated as insufficient sample, not as zero performance.

`engagement_rate_pct` is stored in percentage points: a value of `7.30` represents **7.30%**.

## Limitations

- The data covers five markets and the 2017–2018 period only.
- The analysis is observational and cannot establish causation.
- Time-to-trending is calculated from the recorded publication and first trending dates in the available data.
- Filtering, category mapping, and the country-specific 99th-percentile cap affect the analyzed sample and reported averages.
- Small-sample categories and category-country combinations are excluded from the relevant summaries.

## Repository structure

```text
youtube-trending-analytics/
├── data/
│   ├── processed/
│   └── data_quality_report.txt
├── dashboard/
│   └── YouTube_Trending_Analytics_Dashboard.html
├── notebooks/
│   └── 01_exploratory_analysis.ipynb
├── power-bi/
│   └── YouTube_Trending_Analytics.pbix
├── scripts/
│   ├── 01_prepare_and_analyze.py
│   └── 01_validate_dataset.py
├── sql/
│   ├── 01_data_validation.sql
│   ├── 02_category_analysis.sql
│   ├── 03_country_analysis.sql
│   └── 04_category_country_analysis.sql
├── visuals/
└── README.md
```

## Reproducibility note

The uploaded project archive did not contain the original raw source CSV/JSON files. The processed datasets, notebook, scripts, SQL queries, visuals, Power BI report, and HTML dashboard are included. The original raw source files are not included. To reproduce the full preparation from raw inputs, the original source files and their attribution/licensing details must also be obtained.

## Tools

Python, pandas, NumPy, Jupyter Notebook, PostgreSQL, SQL, Power BI, DAX, HTML, CSS, and JavaScript.
