import pandas as pd
import re
from pathlib import Path
from bertopic import BERTopic
from sentence_transformers import SentenceTransformer
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# -----------------------------
# 1️⃣ Load data
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent.parent
COMB_RESULTS_PATH = BASE_DIR / "data" / "results"
OUTPUT_CSV_PATH = BASE_DIR / "data" / "results" / "linkedin_posts_comments_with_clean_topics.csv"
df = pd.read_csv(COMB_RESULTS_PATH / "linkedin_posts_comments_with_topics.csv")

# -----------------------------
# 2️⃣ Download NLTK resources
# -----------------------------
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

stop_words = set(stopwords.words('english'))

# LinkedIn-specific stopwords
custom_stopwords = {
    "thank", "thanks", "hi", "hello", "dear", "please",
    "he", "she", "me", "we", "us", "his", "her",
    "posted", "ago", "joined", "team", "day", "days",
    "lps", "dpanda", "hocco", "anushka", "rohan"
}
stop_words |= custom_stopwords

lemmatizer = WordNetLemmatizer()

# -----------------------------
# 3️⃣ Cleaning + Lemmatization
# -----------------------------
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    tokens = text.split()
    tokens = [
        lemmatizer.lemmatize(t)
        for t in tokens
        if t not in stop_words and len(t) > 2
    ]
    return " ".join(tokens)

df["post_text_clean"] = df["post_processed_text"].apply(clean_text)
df["comment_text_clean"] = df["comment_processed_comment"].apply(clean_text)

# -----------------------------
# 4️⃣ Embedding Models
# -----------------------------
post_embedding_model = SentenceTransformer("all-mpnet-base-v2")
comment_embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# -----------------------------
# 5️⃣ BERTopic for POSTS
# -----------------------------
post_topic_model = BERTopic(
    embedding_model=post_embedding_model,
    min_topic_size=20,
    verbose=True
)

post_topics, post_probs = post_topic_model.fit_transform(
    df["post_text_clean"].tolist()
)

df["post_topic_id"] = post_topics
df["post_topic_prob"] = [p if p is not None else 0 for p in post_probs]

# ✅ FIX: Proper topic label mapping
post_topic_labels_list = post_topic_model.generate_topic_labels(
    nr_words=5, separator=", "
)

post_topic_labels = dict(
    zip(
        post_topic_model.get_topic_info()["Topic"],
        post_topic_labels_list
    )
)

df["post_topic_label"] = df["post_topic_id"].map(post_topic_labels)

# -----------------------------
# 6️⃣ BERTopic for COMMENTS
# -----------------------------
comment_topic_model = BERTopic(
    embedding_model=comment_embedding_model,
    min_topic_size=10,
    verbose=True
)

comment_topics, comment_probs = comment_topic_model.fit_transform(
    df["comment_text_clean"].tolist()
)

df["comment_topic_id"] = comment_topics
df["comment_topic_prob"] = [p if p is not None else 0 for p in comment_probs]

# ✅ FIX: Proper topic label mapping
comment_topic_labels_list = comment_topic_model.generate_topic_labels(
    nr_words=5, separator=", "
)

comment_topic_labels = dict(
    zip(
        comment_topic_model.get_topic_info()["Topic"],
        comment_topic_labels_list
    )
)

df["comment_topic_label"] = df["comment_topic_id"].map(comment_topic_labels)

# -----------------------------
# 7️⃣ Save output
# -----------------------------
df.to_csv(OUTPUT_CSV_PATH, index=False)

print("✅ Clean and interpretable topics generated for posts and comments!")