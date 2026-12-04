import requests
import time
CHAT_ID = "9199037076"
TOKEN = "9288315567:AAEOMH_DjOitxIClc3zMDhi5g2jgA3vK42Y"
CHAT_ID 


url = "https://query1.finance.yahoo.com/v8/finance/chart/2340.TW"

params = {
    "range": "1d",
    "interval": "1m"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

while True:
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

        telegram_data = {
            "chat_id": CHAT_ID,
            "text": f"合勤控(2340)目前股價：{price}"
        }

        telegram_response = requests.post(
            telegram_url,
            data=telegram_data,
            timeout=20
        )

        telegram_response.raise_for_status()
        print("Telegram訊息傳送成功！")

    except Exception as e:
        print("查詢或傳送錯誤:", e)

    time.sleep(300)
