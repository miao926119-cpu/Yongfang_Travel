import requests
import time
import os
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


url = "https://query1.finance.yahoo.com/v8/finance/chart/3704.TW"

params = {
    "range": "1d",
    "interval": "1m"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

if True:
    try:
        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=20
        )

        print("網站回應狀態:", response.status_code)
        response.raise_for_status()

        data = response.json()
        price = data["chart"]["result"][0]["meta"]["regularMarketPrice"]

        print("合勤控目前股價:", price)
        print("--------------------")

        telegram_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        me_url = f"https://api.telegram.org/bot{TOKEN}/getMe"
        me_response = requests.get(me_url, timeout=20)
        updates_url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
        updates_response = requests.get(updates_url, timeout=20)
        print("Telegram收到的Chat ID：", [u["message"]["chat"]["id"] for u in updates_response.json().get("result", []) if "message" in u])
        telegram_data = {
            "chat_id": CHAT_ID,
            "text": f"合勤控(3704)目前股價：{price}"
        }

        telegram_response = requests.post(
            telegram_url,
            data=telegram_data,
            timeout=20
        )
        print("Telegram回應內容：", telegram_response.text)
        telegram_response.raise_for_status()
        print("Telegram訊息傳送成功！")

    except Exception as e:
        print("查詢或傳送錯誤:", e)

    
