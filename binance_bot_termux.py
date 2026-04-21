from urllib.request import urlopen
import json
import time

# 🔹 Cryptos suivies
SYMBOLS = ["SOLUSDT", "BTCUSDT", "BNBUSDT"]

# 🔹 Seuils alertes
SOL_ALERT_PRICE = 90
BTC_ALERT_PRICE = 80000

while True:
    print("\n--- MAJ ---")

    for symbol in SYMBOLS:
        url = f"https://data-api.binance.vision/api/v3/ticker/24hr?symbol={symbol}"
        data = json.loads(urlopen(url).read().decode("utf-8"))

        price = float(data["lastPrice"])
        change = float(data["priceChangePercent"])

        print(f"{symbol} | prix={price:.4f} | 24h={change:+.2f}%")

        # 🔥 ALERTES PRIX
        if symbol == "SOLUSDT" and price >= SOL_ALERT_PRICE:
            print(f"🚨 ALERTE : SOL >= {SOL_ALERT_PRICE}$")

        if symbol == "BTCUSDT" and price >= BTC_ALERT_PRICE:
            print(f"🚨 ALERTE : BTC >= {BTC_ALERT_PRICE}$")

        # 🚀 ALERTES VARIATION
        if change >= 2:
            print(f"🚀 ALERTE : {symbol} +2% ou plus sur 24h")

        if change <= -2:
            print(f"⚠️ ALERTE : {symbol} -2% ou plus sur 24h")

    time.sleep(10)

