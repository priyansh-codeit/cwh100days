"""Day 93 · News reader solution

Keep fetching separate from filtering so a sample response can test the same logic offline.

Try it: Pass a topic such as sports or use --live with NEWS_API_KEY set.
"""

import argparse
import os


def headlines(data, topic):
    for article in data.get("articles", []):
        title = article.get("title") or ""
        if title and topic.casefold() in title.casefold():
            yield title


def fetch(topic, key):
    import requests

    response = requests.get(
        "https://newsapi.org/v2/everything",
        params={"q": topic, "language": "en"},
        headers={"X-Api-Key": key},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("topic", nargs="?", default=None)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    args.topic = (args.topic or input("Topic [python]: ")).strip() or "python"
    data = {
        "articles": [
            {"title": "Python club opens"},
            {"title": "College sports day"},
            {},
        ]
    }
    if args.live:
        key = os.getenv("NEWS_API_KEY")
        if not key:
            parser.error("Set NEWS_API_KEY for live news")
        import requests

        try:
            data = fetch(args.topic, key)
        except (requests.RequestException, ValueError) as error:
            parser.error(f"News unavailable: {error}")
    matches = list(headlines(data, args.topic))
    print("\n".join(matches) or "No matching headlines")


if __name__ == "__main__":
    main()
