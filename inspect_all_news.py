import requests
import xml.etree.ElementTree as ET

url = "https://www.irna.ir/rss"

response = requests.get(
    url,
    timeout=20,
    headers={"User-Agent": "Mozilla/5.0"}
)

root = ET.fromstring(response.content)
items = root.findall(".//item")

print("تعداد کل خبرهای موجود در خوراک ایرنا:", len(items))

for index, item in enumerate(items, start=1):
    print(index, "-", item.findtext("title", ""))
