import pandas as pd
import json
from pathlib import Path
import numpy as np

# -----------------------------
# 1️⃣ Paths
# -----------------------------
BASE_DIR = Path(r"C:\Users\boban\OneDrive\Desktop\LinkedinManu\data\results")
INPUT_CSV = BASE_DIR / "posts_comments_topics_long.csv"
OUTPUT_JSON = BASE_DIR / "posts_comments_topics_nested.json"

# -----------------------------
# 2️⃣ Load CSV
# -----------------------------
df = pd.read_csv(INPUT_CSV)
print(f"Total rows in CSV: {len(df)}")

# -----------------------------
# 3️⃣ Helper to convert all types to Python native
# -----------------------------
def to_python_type(val):
    if pd.isna(val):
        return None
    if isinstance(val, (np.integer,)):
        return int(val)
    if isinstance(val, (np.floating,)):
        return float(val)
    if isinstance(val, (np.bool_)):
        return bool(val)
    return val

# -----------------------------
# 4️⃣ Identify post + comment columns
# -----------------------------
post_cols = [c for c in df.columns if c.startswith("post_")]
comment_cols = [c for c in df.columns if c.startswith("comment_")]

# -----------------------------
# 5️⃣ Group by post_urn_id and create nested JSON
# -----------------------------
nested = []

for post_id, group in df.groupby("post_urn_id"):
    # Post data (take first row)
    first_row = group.iloc[0]
    post_data = {col.replace("post_", ""): to_python_type(first_row[col]) for col in post_cols}
    post_data["post_urn_id"] = to_python_type(post_id)

    # Comments for this post
    comments = []
    for _, row in group.iterrows():
        if pd.notna(row.get("comment_Comment")):
            comment = {col.replace("comment_", ""): to_python_type(row[col]) for col in comment_cols}
            comments.append(comment)

    # Comment-level stats
    comment_stats = {
        "total_comments": len(comments),
        "positive_comments": sum(1 for c in comments if c.get("comment_sentiment_label") == "Positive"),
        "negative_comments": sum(1 for c in comments if c.get("comment_sentiment_label") == "Negative"),
        "neutral_comments": sum(1 for c in comments if c.get("comment_sentiment_label") == "Neutral"),
        "avg_sentiment_compound": round(
            sum((c.get("comment_sentiment_compound") or 0) for c in comments) / len(comments), 4
        ) if comments else 0
    }

    # Final nested record
    post_data["comments"] = comments
    post_data["comment_stats"] = comment_stats

    nested.append(post_data)

# -----------------------------
# 6️⃣ Save JSON
# -----------------------------
with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
    json.dump(nested, f, indent=2, ensure_ascii=False)

print(f"✅ Nested JSON created at {OUTPUT_JSON}")
print(f"Total posts: {len(nested)}")
