import requests
import xml.etree.ElementTree as ET

url = "https://www.irna.ir/rss"
response = requests.get(url, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
root = ET.fromstring(response.content)

for item in root.findall(".//item")[:20]:
    print("-" * 60)
    print(item.findtext("title", ""))
    print(item.findtext("description", ""))
