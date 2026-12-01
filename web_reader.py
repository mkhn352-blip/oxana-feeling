import requests
from bs4 import BeautifulSoup

def read_page(url):
    try:
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=15
        )
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()

        return soup.get_text(" ", strip=True)

    except Exception as error:
        return f"خطا در خواندن صفحه: {error}"

if __name__ == "__main__":
    url = input("آدرس صفحه را وارد کن: ").strip()
    print(read_page(url)[:5000])
