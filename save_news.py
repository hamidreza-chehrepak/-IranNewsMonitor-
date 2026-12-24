import json
import requests
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime
from news_engine import find_related_topics

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = DATA_DIR / "matched_news.json"

sources = {
    "ایرنا": "https://www.irna.ir/rss",
    "ایسنا": "https://www.isna.ir/rss",
    "مهر": "https://www.mehrnews.com/rss"
}

if OUTPUT_FILE.exists():
    with open(OUTPUT_FILE, "r", encoding="utf-8-sig") as file:
        saved_news = json.load(file)
else:
    saved_news = []

saved_links = {news["link"] for news in saved_news if news.get("link")}

new_count = 0

for source_name, url in sources.items():
    try:
        response = requests.get(
            url,
            timeout=25,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        root = ET.fromstring(response.content)

        for item in root.findall(".//item"):
            title = item.findtext("title", "").strip()
            description = item.findtext("description", "").strip()
            link = item.findtext("link", "").strip()

            topics = find_related_topics(title, description)

            if topics and link and link not in saved_links:
                saved_news.append({
                    "title": title,
                    "description": description,
                    "link": link,
                    "source": source_name,
                    "topics": topics,
                    "status": "نیازمند بررسی",
                    "detected_at": datetime.now().isoformat(timespec="seconds")
                })

                saved_links.add(link)
                new_count += 1

    except Exception as error:
        print("خطا در", source_name, ":", str(error))

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(saved_news, file, ensure_ascii=False, indent=4)

print("=" * 50)
print("خبرهای جدید ذخیره‌شده:", new_count)
print("مجموع خبرهای ذخیره‌شده:", len(saved_news))
print("محل ذخیره:", OUTPUT_FILE)
