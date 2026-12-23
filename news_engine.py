import re

def normalize_text(text):
    text = str(text).strip()
    text = text.replace("ي", "ی")
    text = text.replace("ك", "ک")
    text = text.replace("ة", "ه")
    text = text.replace("\u200c", " ")
    text = re.sub(r"[ًٌٍَُِّْـ]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text


TOPICS = {
    "کنکور سراسری ۱۴۰۶": [
        "کنکور سراسری",
        "آزمون سراسری",
        "ثبت نام کنکور",
        "نام نویسی کنکور",
        "داوطلبان کنکور"
    ],

    "ترمیم معدل ۱۴۰۶": [
        "ترمیم معدل",
        "ترمیم نمره",
        "ایجاد سابقه تحصیلی",
        "سابقه تحصیلی"
    ],

    "مسکن استیجاری زوج های جوان ۱۴۰۵": [
        "مسکن استیجاری",
        "مسکن زوج های جوان",
        "طرح آشیان",
        "ثبت نام مسکن استیجاری"
    ]
}


def find_related_topics(title, description=""):
    news_text = normalize_text(title + " " + description)
    matched_topics = []

    for topic, keywords in TOPICS.items():
        for keyword in keywords:
            if normalize_text(keyword) in news_text:
                matched_topics.append(topic)
                break

    return matched_topics


if __name__ == "__main__":
    title = "آغاز ثبت نام داوطلبان آزمون سراسری"
    description = "زمان نام نویسی داوطلبان اعلام شد."

    results = find_related_topics(title, description)

    print("عنوان خبر:", title)
    print("موضوعات شناسایی شده:")

    for topic in results:
        print("-", topic)

    if not results:
        print("موضوع مرتبطی پیدا نشد.")
