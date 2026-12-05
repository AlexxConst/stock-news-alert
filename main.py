import json
import os

import requests
from dotenv import load_dotenv, dotenv_values

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

load_dotenv()
ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
TELEGRAM_BOT_API = os.getenv("TELEGRAM_BOT_API")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

TELEGRAM_ENDPOINT = f"https://api.telegram.org/bot{TELEGRAM_BOT_API}/getMe"
print("TELEGRAM_BOT_API" in dotenv_values())
print(list(dotenv_values().keys()))

parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": ALPHA_VANTAGE_API_KEY,
}

response = requests.get(STOCK_ENDPOINT, params=parameters)
response.raise_for_status()
data = response.json()
list_data = list(data["Time Series (Daily)"].values())

yesterday_closing_price = float(list_data[0]["4. close"])
day_before_yesterday_closing_price = float(list_data[1]["4. close"])

difference = yesterday_closing_price - day_before_yesterday_closing_price
percentage = difference / day_before_yesterday_closing_price * 100

if abs(percentage) > 5:
    response = requests.get(
        NEWS_ENDPOINT, params={"q": COMPANY_NAME, "apiKey": NEWS_API_KEY, "language": "en", "searchIn": "title"}
    )
    response.raise_for_status()
    data = response.json()
    three_news = data["articles"][:3]
    formatted_articles = [f"{article['title']} {article['description']}" for article in three_news]

    for message in formatted_articles:
        telegram_params = {
            "text": message,
            "chat_id": TELEGRAM_CHAT_ID,
        }

        response = requests.get(f"https://api.telegram.org/bot{TELEGRAM_BOT_API}/sendMessage",
                                params=telegram_params)
        response.raise_for_status()
        print(response.json())
