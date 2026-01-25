import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

INPUT = BASE_DIR / "data" / "results" / "combined_posts_comments_long.csv"
OUTPUT = BASE_DIR / "data" / "results" / "combined_posts_comments.csv"

df = pd.read_csv(INPUT)

# -----------------------------
# Keep only post-level columns
# -----------------------------
post_cols = [c for c in df.columns if c.startswith("post_")]

post_df = (
    df[post_cols]
    .drop_duplicates(subset=["post_urn_id"])
    .reset_index(drop=True)
)

post_df.to_csv(OUTPUT, index=False)

print("✅ Post-level file created")
print(f"   Rows (posts): {len(post_df)}")
print(f"   Output: {OUTPUT}")
