from memory import remember, recall
from local_search import search_local
from web_reader import read_page

print("🌌 OXANA GALAXY آماده است.")
print("دستورها:")
print("حافظه")
print("یادآوری کن [متن]")
print("جستجو [عبارت]")
print("وب [آدرس صفحه]")
print("خروج")

while True:
    try:
        message = input("\nتو: ").strip()

        if message == "خروج":
            print("OXANA: تا دیدار بعد! ❤️")
            break

        elif message.startswith("یادآوری کن "):
            note = message[len("یادآوری کن "):].strip()
            if note:
                remember(note)
                print("OXANA: ذخیره کردم.")

        elif message == "حافظه":
            items = recall()
            print("OXANA: چیزهایی که به خاطر دارم:")
            for item in items:
                print("-", item[0])

        elif message.startswith("جستجو "):
            query = message[len("جستجو "):].strip()
            results = search_local(query)
            if results:
                print("OXANA: این نتایج را پیدا کردم:")
                for name, number, content in results:
                    print(f"- {name}: {content}")
            else:
                print("OXANA: نتیجه‌ای پیدا نکردم.")

        elif message.startswith("وب "):
            url = message[len("وب "):].strip()
            if not url.startswith(("http://", "https://")):
                print("OXANA: آدرس باید با http:// یا https:// شروع شود.")
            else:
                print("OXANA: دارم صفحه را می‌خوانم...")
                print(read_page(url)[:5000])

        else:
            print("OXANA: فرمان را نشناختم. بنویس «حافظه»، «جستجو» یا «وب».")

    except KeyboardInterrupt:
        print("\nOXANA: تا دیدار بعد! ❤️")
        break
    except Exception as error:
        print("OXANA: خطایی رخ داد:", error)
