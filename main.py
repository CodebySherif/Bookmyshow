import time
import requests

# ========= CONFIG =========
MOVIE_NAME = "Jana Nayagan"
CITY = "Pondicherry"

MOVIE_URL = "https://in.bookmyshow.com/pondicherry/movies/jana-nayagan/ET00430817"

BOT_TOKEN = "8284515366:AAHdfXQS5baA4OjGjyujTZLtU8S_3sMC_TU"
CHAT_ID = 1354711780   # MUST be integer

CHECK_INTERVAL = 600  # 10 minutes
# ==========================

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot8284515366:AAHdfXQS5baA4OjGjyujTZLtU8S_3sMC_TU/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }
    response = requests.post(url, json=payload)
    print("Telegram API response:", response.text)


print("🚀 Cloud Ticket Notifier Started...")

# 🔴 FORCE TEST MESSAGE (VERY IMPORTANT)
while True:
    print("🔍 Checking booking status...")
    response = requests.get(MOVIE_URL, headers=HEADERS)

    if "book tickets" in response.text.lower():
        message = f"""🎉 BOOKING OPEN!

🎬 Movie: {MOVIE_NAME}
📍 City: {CITY}

👉 Book now:
{MOVIE_URL}
"""
        send_telegram_message(message)
        print("✅ Telegram notification sent!")
        break
    else:
        print("❌ Not open yet")

    time.sleep(CHECK_INTERVAL)
