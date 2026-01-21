# LinkedIn Posts & Comments Sentiment Analysis

This project scrapes, cleans, and analyzes LinkedIn posts and comments, performing sentiment analysis and producing structured outputs for easy analysis.

---

## **Features**
- Cleans raw CSVs and removes unnecessary columns  
- Combines author first/last names into `author/full_name`  
- Performs sentiment analysis on posts and comments (Positive, Neutral, Negative)  
- Merges posts and comments into:
  - **Long CSV** (one row per comment)  
  - **Nested JSON** (post objects with nested comments)  
- Generates summary statistics:
  - Total posts and comments  
  - Posts with/without comments  
  - Sentiment distributions  
  - Top commented posts  

---

## **Project Structure**
```
LinkedInManu/
│
├── data/raw/ # Raw downloaded CSVs
├── data/processed/ # Cleaned CSVs
├── data/results/ # Combined outputs (CSV + JSON)
├── src/analysis/ # Cleaning & sentiment scripts
├── src/visualization/ # Plotting scripts
└── src/remove_duplicates.py # Remove duplicate files

```
---

## **Installation & Usage**

# Activate environment
python -m venv lnkd
lnkd\Scripts\activate   # Windows
# Install dependencies
pip install pandas nltk matplotlib seaborn
# Download NLTK resources
python -m nltk.downloader vader_lexicon punkt stopwords

---

## **Outputs**

Long CSV: data/results/combined_posts_comments_long.csv

Nested JSON: data/results/combined_posts_comments_nested.json

Includes posts, comments, author info, post stats, and sentiment labels.


---

## **Contact**

Author: Dania Boban

LinkedIn: https://www.linkedin.com/in/daniaboban
