import json
from datetime import datetime, timedelta

with open("data/articles.json", "r") as file:
    articles = json.load(file)

cleaned_articles = []
duplicate_articles = set()

for article in articles:
    title = article["title"].strip()
    topic = article["topic"].lower().strip()

    try:
        date = datetime.strptime(article["date"], "%Y-%m-%d").date()
    except ValueError:
        date = datetime.strptime(article["date"], "%m/%d/%Y").date()

    if title.lower() not in duplicate_articles:
        duplicate_articles.add(title.lower())

        cleaned_articles.append({
            "title": title,
            "topic": topic,
            "date": date
        })

weekly_count = {}

for article in cleaned_articles:
    date = article["date"]
    topic = article["topic"]

    week_start = date - timedelta(days=date.weekday())
    week = str(week_start)

    if week not in weekly_count:
        weekly_count[week] = {}

    if topic not in weekly_count[week]:
        weekly_count[week][topic] = 0

    weekly_count[week][topic] += 1

print("Articles published per topic per calendar week are: \n")
for week in sorted(weekly_count):
    print("Week Starting: ", week)

    for topic, count in weekly_count[week].items():
        print(topic, ":", count)

    print()