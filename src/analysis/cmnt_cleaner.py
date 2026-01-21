import pandas as pd
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parents[1]

folder = BASE_DIR / 'data' / 'raw' / 'comments'
output_folder = BASE_DIR / 'data' / 'processed' / 'comments'
output_folder.mkdir(parents=True, exist_ok=True)

cols_to_drop = ['First Name', 'Last Name', 'Type', 'Is Edited', 
                'Replies Count', 'Is Post Author', 'Has Reply From Post Author','Comment Hash','Post Hash']

for csv_file in folder.glob("*.csv"):
    print(f"Processing: {csv_file.name}")
    
    try:
        df = pd.read_csv(csv_file)
        df.drop(columns=[c for c in cols_to_drop if c in df.columns], inplace=True, errors='ignore')

        # Extract first valid number from Comment URN
        number = None
        if 'Comment URN' in df.columns:
            for urn in df['Comment URN'].dropna():
                match = re.search(r'(?:activity|ugcPost):(\d+)', urn)
                if match:
                    number = match.group(1)
                    break

        if not number:
            print(f"  ⚠️ Could not extract number from URN, using original filename")
            number = csv_file.stem

        # Ensure unique filename
        new_name = f"linkedin-{number}.csv"
        output_path = output_folder / new_name
        counter = 1
        while output_path.exists():
            new_name = f"linkedin-{number}_{counter}.csv"
            output_path = output_folder / new_name
            counter += 1

        df.to_csv(output_path, index=False)
        print(f"Saved → {output_path}\n")
        
    except Exception as e:
        print(f"  ❌ Error processing {csv_file.name}: {e}\n")
        continue

print("Automation completed.")
