import json
import pandas as pd
from textblob import TextBlob
import time

while True:
    with open("data/raw_posts.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    df["description"] = df["description"].fillna("")
    df["engagement_score"] = df["title"].str.len() + df["description"].str.len()

    def get_sentiment(text):
        polarity = TextBlob(text).sentiment.polarity
        if polarity > 0: return "Positive"
        elif polarity < 0: return "Negative"
        else: return "Neutral"

    df["sentiment"] = df["title"].apply(get_sentiment)

    df.to_json("data/processed_posts.json", orient="records", indent=4)
    print("✅ Data processed successfully!")

    time.sleep(30)  # Update every 5 minutes
