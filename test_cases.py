from news_engine import find_related_topics

tests = [
    "مهلت ثبت نام آزمون سراسری تمدید شد",
    "امکان ایجاد سابقه تحصیلی برای داوطلبان فراهم شد",
    "ثبت نام طرح آشیان آغاز شد",
    "فعالیت شبکه پستی قزوین در تعطیلات ادامه دارد"
]

for title in tests:
    print("=" * 50)
    print("خبر:", title)
    result = find_related_topics(title)
    print("تشخیص:", result if result else "نامرتبط")
