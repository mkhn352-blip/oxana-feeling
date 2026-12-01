import requests
from bs4 import BeautifulSoup
from urllib.parse import quote

def search_web(query):
    url = "https://html.duckduckgo.com/html/?q=" + quote(query)
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers, timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        results = soup.select(".result")
        for item in results[:5]:
            title = item.select_one(".result__title")
            link = item.select_one(".result__url")
            snippet = item.select_one(".result__snippet")

            if title:
                print("\nعنوان:", title.get_text(" ", strip=True))
            if link:
                print("لینک:", link.get_text(" ", strip=True))
            if snippet:
                print("توضیح:", snippet.get_text(" ", strip=True))

        if not results:
            print("نتیجه‌ای پیدا نشد یا موتور جست‌وجو دسترسی را محدود کرده است.")

    except Exception as error:
        print("خطا در جست‌وجو:", error)

if __name__ == "__main__":
    query = input("چه چیزی جست‌وجو کنم؟ ")
    search_web(query)

