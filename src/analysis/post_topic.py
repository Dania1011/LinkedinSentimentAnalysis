import pandas as pd
from bertopic import BERTopic

df = pd.read_csv(
    "data/results/combined_posts_comments.csv"
)

post_texts = df["post_processed_text"].astype(str).tolist()

model = BERTopic(verbose=True)
topics, probs = model.fit_transform(post_texts)

df["post_topic_id"] = topics
df["post_topic_label"] = [
    ", ".join([w[0] for w in model.get_topic(t)[:5]])
    if t != -1 else "Outlier"
    for t in topics
]

df.to_csv(
    "data/results/post_topics.csv",
    index=False
)

print("✅ Post topics generated")
