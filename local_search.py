from pathlib import Path
from memory import remember, recall

def search_local(query):
    files = list(Path(".").glob("*.py"))
    words = query.lower().split()
    results = []

    for file in files:
        try:
            content = file.read_text(encoding="utf-8")
            for number, line in enumerate(content.splitlines(), 1):
                if any(word in line.lower() for word in words):
                    results.append((file.name, number, line.strip()))
        except Exception:
            pass

    memories = recall(100)

    for item in memories:
        if any(word in item[0].lower() for word in words):
            results.append(("حافظه", 0, item[0]))

    return results[:20]

if __name__ == "__main__":
    print("🌌 جست‌وجوی محلی OXANA آماده است.")
    query = input("چه چیزی جست‌وجو کنم؟ ")
    results = search_local(query)

    if results:
        for name, number, text in results:
            print(f"\n{name} | خط {number}: {text}")
    else:
        print("در فایل‌ها و حافظهٔ محلی نتیجه‌ای پیدا نشد.")
