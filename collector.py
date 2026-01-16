import requests
import json
import time

API_KEY = "83cacc99c8114b569cf7c374c362a435"
URL = "https://newsapi.org/v2/everything"
QUERY = "technology OR AI OR data science"

while True:
    params = {
        "q": QUERY,
        "language": "en",
        "pageSize": 10,
        "apiKey": API_KEY
    }

    response = requests.get(URL, params=params)
    data = response.json()

    articles_data = []
    for article in data.get("articles", []):
        articles_data.append({
            "title": article["title"],
            "description": article["description"],
            "source": article["source"]["name"],
            "published_at": article["publishedAt"]
        })

    with open("data/raw_posts.json", "w", encoding="utf-8") as f:
        json.dump(articles_data, f, indent=4)

    print("✅ News data updated!")

    # Wait 5 minutes before next fetch
    time.sleep(30)  # 300 seconds = 5 minutes
