import pandas as pd
from bertopic import BERTopic

df = pd.read_csv(
    "data/results/combined_posts_comments_long.csv"
)

comment_texts = df["comment_processed_comment"].astype(str).tolist()

model = BERTopic(verbose=True)
topics, probs = model.fit_transform(comment_texts)

df["comment_topic_id"] = topics
df["comment_topic_label"] = [
    ", ".join([w[0] for w in model.get_topic(t)[:5]])
    if t != -1 else "Outlier"
    for t in topics
]

df.to_csv(
    "data/results/comment_topics.csv",
    index=False
)

print("✅ Comment topics generated")
