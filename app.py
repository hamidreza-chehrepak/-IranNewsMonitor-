import json
from pathlib import Path
from datetime import date, timedelta

import jdatetime
from flask import Flask, render_template

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent

with open(
    BASE_DIR / "data" / "opportunities.json",
    encoding="utf-8-sig"
) as file:
    opportunities = json.load(file)

weekdays = [
    "دوشنبه", "سه‌شنبه", "چهارشنبه", "پنج‌شنبه",
    "جمعه", "شنبه", "یکشنبه"
]

months = [
    "فروردین", "اردیبهشت", "خرداد", "تیر",
    "مرداد", "شهریور", "مهر", "آبان",
    "آذر", "دی", "بهمن", "اسفند"
]


def load_matched_news():
    news_file = BASE_DIR / "data" / "matched_news.json"

    if not news_file.exists():
        return []

    try:
        with open(news_file, encoding="utf-8-sig") as file:
            news = json.load(file)

        return news if isinstance(news, list) else []

    except (json.JSONDecodeError, OSError):
        return []


@app.route("/")
def home():
    news = load_matched_news()
    return render_template("index.html", news=news)


@app.route("/calendar")
def calendar():
    dates = []

    for i in range(30):
        current_date = date.today() + timedelta(days=i)
        jalali_date = jdatetime.date.fromgregorian(date=current_date)
        key = jalali_date.strftime("%Y-%m-%d")

        items = [
            opportunity
            for opportunity in opportunities
            if opportunity["start"] <= key <= opportunity["end"]
        ]

        dates.append({
            "weekday": weekdays[current_date.weekday()],
            "date": (
                f"{jalali_date.day} "
                f"{months[jalali_date.month - 1]} "
                f"{jalali_date.year}"
            ),
            "count": len(items),
            "items": items
        })

    return render_template("calendar.html", dates=dates)


if __name__ == "__main__":
    app.run(debug=True)
