
import requests
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

URL = "https://trends.google.com/trending/rss?geo=US"

def get_trends():
    print("Starting Trend Research...")

    try:
        response = requests.get(
            URL,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=30
        )
        response.raise_for_status()

        root = ET.fromstring(response.content)
        items = root.findall(".//item")

        trends = []

        for item in items[:20]:
            title = item.findtext("title", "").strip()

            if title:
                trends.append(title)

        print(f"Found {len(trends)} trending topics")

        for number, topic in enumerate(trends, 1):
            print(f"{number}. {topic}")

        with open("trends.txt", "w", encoding="utf-8") as file:
            file.write(
                "Updated: " +
                datetime.now(timezone.utc).isoformat() +
                "\n\n"
            )
            file.write("\n".join(trends))

    except Exception as error:
        print("Research failed:", error)
        raise

if __name__ == "__main__":
    get_trends()
