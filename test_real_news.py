import requests
import xml.etree.ElementTree as ET
from news_engine import find_related_topics

url = "https://www.irna.ir/rss"

response = requests.get(
    url,
    timeout=20,
    headers={"User-Agent": "Mozilla/5.0"}
)

response.raise_for_status()
root = ET.fromstring(response.content)

checked = 0
found = 0

for item in root.findall(".//item"):
    title = item.findtext("title", "")
    description = item.findtext("description", "")
    link = item.findtext("link", "")

    checked += 1
    topics = find_related_topics(title, description)

    if topics:
        found += 1
        print("=" * 50)
        print("خبر:", title)
        print("موضوع:", ", ".join(topics))
        print("لینک:", link)

print("=" * 50)
print("تعداد کل خبرهای بررسی‌شده:", checked)
print("تعداد خبرهای مرتبط:", found)
