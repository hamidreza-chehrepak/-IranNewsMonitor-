import requests

sources = {
    "ايرنا": "https://www.irna.ir/rss",
    "ایسنا": "https://www.isna.ir/rss",
    "مهر": "https://www.mehrnews.com/rss",
    "تسنیم": "https://www.tasnimnews.com/fa/rss",
    "خبرگزاری صداوسیما": "https://www.iribnews.ir/fa/rss"
}

for name, url in sources.items():
    try:
        response = requests.get(
            url,
            timeout=20,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        content_type = response.headers.get("Content-Type", "")

        print("=" * 50)
        print("منبع:", name)
        print("وضعیت:", response.status_code)
        print("نوع محتوا:", content_type)
        print("اندازه پاسخ:", len(response.content))

    except Exception as error:
        print("=" * 50)
        print("منبع:", name)
        print("خطا:", type(error).__name__, str(error))
