import requests
import xml.etree.ElementTree as ET
from news_engine import find_related_topics

sources = {
    "ایرنا": "https://www.irna.ir/rss",
    "ایسنا": "https://www.isna.ir/rss",
    "مهر": "https://www.mehrnews.com/rss"
}

total = 0
matched = 0

for name, url in sources.items():
    print("\n" + "=" * 55)
    print("در حال بررسی:", name)

    try:
        response = requests.get(
            url,
            timeout=25,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        root = ET.fromstring(response.content)
        items = root.findall(".//item")

        print("تعداد خبرها:", len(items))

        for item in items:
            title = item.findtext("title", "")
            description = item.findtext("description", "")
            link = item.findtext("link", "")

            total += 1
            topics = find_related_topics(title, description)

            if topics:
                matched += 1
                print("-" * 45)
                print("خبر:", title)
                print("موضوع:", ", ".join(topics))
                print("لینک:", link)

    except Exception as error:
        print("خطا:", type(error).__name__, str(error))

print("\n" + "=" * 55)
print("مجموع خبرهای بررسی‌شده:", total)
print("خبرهای مرتبط:", matched)
