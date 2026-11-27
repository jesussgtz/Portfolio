
from pathlib import Path
import pandas as pd

# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "processed"

# Load the detailed dataset
file_path = DATA_DIR / "video_level_dataset.csv"
df = pd.read_csv(file_path)

print("=" * 55)
print("YOUTUBE TRENDING ANALYTICS")
print("DATA QUALITY REPORT")
print("=" * 55)

# 1. Dataset dimensions
print("\n1. DATASET OVERVIEW")
print(f"Total records: {len(df):,}")
print(f"Total columns: {len(df.columns)}")
print(f"Unique video IDs: {df['video_id'].nunique():,}")
print(f"Countries: {df['country'].nunique()}")
print(f"Categories: {df['category'].nunique()}")

# 2. Missing values
print("\n2. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0] if missing.any() else "No missing values found.")

# 3. Duplicate records
print("\n3. DUPLICATE CHECKS")
duplicate_pairs = df.duplicated(
    subset=["video_id", "country"]
).sum()

print(f"Duplicate video-country pairs: {duplicate_pairs:,}")

# 4. Country distribution
print("\n4. RECORDS BY COUNTRY")
print(df["country"].value_counts().to_string())

# 5. Numerical validation
print("\n5. NUMERICAL CHECKS")

print(f"Views <= 0: {(df['views'] <= 0).sum():,}")
print(f"Negative likes: {(df['likes'] < 0).sum():,}")
print(f"Negative comments: {(df['comment_count'] < 0).sum():,}")
print(f"Negative days to trend: {(df['days_to_trend'] < 0).sum():,}")
print(f"Days to trend above 90: {(df['days_to_trend'] > 90).sum():,}")
print(f"Negative engagement rates: {(df['engagement_rate_pct'] < 0).sum():,}")

# 6. Engagement distribution
print("\n6. ENGAGEMENT RATE SUMMARY")
print(df["engagement_rate_pct"].describe().round(3))

# 7. Final assessment
print("\n7. VALIDATION SUMMARY")

checks = {
    "Required columns present": all(
        col in df.columns for col in [
            "video_id", "category", "country", "views",
            "likes", "comment_count", "days_to_trend",
            "engagement_rate_pct"
        ]
    ),
    "No missing values": not df.isnull().any().any(),
    "No duplicate video-country pairs": duplicate_pairs == 0,
    "All views are positive": (df["views"] > 0).all(),
    "No negative engagement rates": (df["engagement_rate_pct"] >= 0).all(),
    "Trending delay within 0-90 days": df["days_to_trend"].between(0, 90).all()
}

for check, passed in checks.items():
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {check}")

print("\nValidation report completed.")
