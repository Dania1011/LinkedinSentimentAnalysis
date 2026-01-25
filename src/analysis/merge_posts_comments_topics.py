import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
POSTS = BASE_DIR / "data" / "results" / "post_topics.csv"
COMMENTS = BASE_DIR / "data" / "results" / "comment_topics.csv"
OUTPUT = BASE_DIR / "data" / "results" / "posts_comments_topics_long.csv"

# Load CSVs
posts_df = pd.read_csv(POSTS)
comments_df = pd.read_csv(COMMENTS)

# Only keep comment columns we need
comment_cols = [
    "post_urn_id",
    "comment_Full Name",
    "comment_Profile URL",
    "comment_Headline",
    "comment_Comment",
    "comment_Timestamp",
    "comment_Comment URN",
    "comment_Comment Hash",
    "comment_Post URN",
    "comment_Post Hash",
    "comment_processed_comment",
    "comment_sentiment_negative",
    "comment_sentiment_neutral",
    "comment_sentiment_positive",
    "comment_sentiment_compound",
    "comment_sentiment_label",
    "comment_topic_id",
    "comment_topic_label"
]
comments_df = comments_df[comment_cols]

# Merge on post_urn_id
merged_df = pd.merge(
    posts_df,
    comments_df,
    on="post_urn_id",
    how="left"
)

print("Merged shape:", merged_df.shape)
print("Sample rows:")
print(merged_df[["post_urn_id", "post_topic_label", "comment_topic_label"]].head())

# Save
merged_df.to_csv(OUTPUT, index=False)
print(f"✅ Unified LONG file created\nOutput: {OUTPUT}")
