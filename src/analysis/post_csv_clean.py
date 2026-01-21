import pandas as pd
from pathlib import Path

# Path to the single CSV
csv_file = Path(r"C:\Users\boban\OneDrive\Desktop\LinkedinManu\data\raw\dataset_linkedin-profile-posts_2026-01-19_08-08-37-727.csv")

# Output folder
output_folder = csv_file.parent.parent / 'processed'
output_folder.mkdir(parents=True, exist_ok=True)

# Columns to keep in final CSV
columns_to_keep = [
    'author/headline',
    'author/profile_url',
    'author/username',
    'full_urn',
    'post_type',
    'posted_at/date',
    'posted_at/timestamp',
    'stats/celebrate',
    'stats/comments',
    'stats/funny',
    'stats/insight',
    'stats/like',
    'stats/love',
    'stats/reposts',
    'stats/support',
    'stats/total_reactions',
    'text',
    'url',
    'author/full_name'  # we will create this if it doesn't exist yet
]

try:
    # Read CSV
    df = pd.read_csv(csv_file)

    # Create 'author/full_name' column if first_name and last_name exist
    if 'author/first_name' in df.columns and 'author/last_name' in df.columns:
        df['author/full_name'] = (
            df['author/first_name'].fillna('') + ' ' + df['author/last_name'].fillna('')
        ).str.strip()
        print("Created 'author/full_name' column")

    # Keep only the selected columns
    # If some columns are missing in your CSV, this will safely keep only existing ones
    df_cleaned = df[[c for c in columns_to_keep if c in df.columns]]

    # Save cleaned CSV
    output_path = output_folder / csv_file.name
    df_cleaned.to_csv(output_path, index=False)
    print(f"Saved cleaned CSV → {output_path}")

except Exception as e:
    print(f"❌ Error processing {csv_file.name}: {e}")
