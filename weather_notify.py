
import os
import requests
from datetime import datetime

# Telegram 設定：沿用 GitHub Secrets
BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

# 天氣地點：暫以板橋作為範例
LOCATION = "新北市板橋"
LATITUDE = 25.012
LONGITUDE = 121.461

THRESHOLD = 60


def send_telegram(message):

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    response = requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": message
        },
        timeout=20
    )

    response.raise_for_status()

    if not response.json().get("ok"):
        raise RuntimeError("Telegram 傳送失敗")


def check_weather():

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "daily": "precipitation_probability_max",
        "forecast_days": 1,
        "timezone": "Asia/Taipei"
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    date = data["daily"]["time"][0]

    probability = data["daily"][
        "precipitation_probability_max"
    ][0]

    if probability is None:
        raise ValueError("沒有取得降雨機率")

    print(f"{LOCATION} 降雨機率：{probability}%")

    if probability > THRESHOLD:

        message = (
            "☔ 永芳旅行社天氣提醒\n\n"
            f"地點：{LOCATION}\n"
            f"日期：{date}\n"
            f"最高降雨機率：{probability}%\n\n"
            "🌧️ 降雨機率超過60%\n"
            "出門記得攜帶雨傘！"
        )

        send_telegram(message)

    else:
        print("降雨機率未超過60%，不發送提醒")


if __name__ == "__main__":

    print("開始查詢天氣")

    check_weather()

    print("天氣通知執行完成")
