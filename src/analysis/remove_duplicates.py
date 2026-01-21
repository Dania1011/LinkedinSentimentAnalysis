import pandas as pd
from pathlib import Path
import hashlib
import re

BASE_DIR = Path(__file__).resolve().parents[1]
comments_dir = BASE_DIR / 'data' / 'processed' / 'comments'

def dataframe_hash(df):
    df_sorted = df.sort_index(axis=1)
    df_str = df_sorted.to_csv(index=False)
    return hashlib.md5(df_str.encode()).hexdigest()

seen = {}
deleted = 0

for csv_file in comments_dir.glob("linkedin-*.csv"):
    try:
        df = pd.read_csv(csv_file)
        file_hash = dataframe_hash(df)

        if file_hash in seen:
            print(f"🗑️ Deleting duplicate → {csv_file.name}")
            csv_file.unlink()
            deleted += 1
        else:
            seen[file_hash] = csv_file.name

    except Exception as e:
        print(f"❌ Error reading {csv_file.name}: {e}")

print(f"\n✅ Cleanup completed — {deleted} duplicate files removed.")
