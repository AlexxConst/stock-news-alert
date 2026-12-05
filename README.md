Stock News Alert

A small Python program that watches a stock price and sends news to Telegram when the price changes a lot.

Built as the Day 36 project of the "100 Days of Python" course.

What it does
Gets the daily prices of a stock (default: TSLA) from the Alpha Vantage API.
Compares the closing price of the last two trading days and calculates the change in percent.
If the price went up or down by more than 5%, it gets the 3 latest news articles about the company from NewsAPI.
Sends each article (headline and short description) as a separate message to your Telegram chat through a Telegram bot.
Requirements
Python 3
Free API keys for Alpha Vantage and NewsAPI
A Telegram bot token (create a bot with @BotFather) and your chat ID
Setup
Clone the repository and open the project folder.
Create and activate a virtual environment:
python3 -m venv .venv
source .venv/bin/activate
Install the libraries:
pip install -r requirements.txt
Create a file named .env in the project folder with these variables (put your own values after =, without quotes or spaces):
ALPHA_VANTAGE_API_KEY=
NEWS_API_KEY=
TELEGRAM_BOT_API=
TELEGRAM_CHAT_ID=

The .env file is listed in .gitignore, so your keys are not uploaded to GitHub. 5. Write to your bot in Telegram once (for example /start), so it is allowed to send messages to you.

Run
python main.py

To track another stock, change STOCK_NAME and COMPANY_NAME at the top of main.py.

Notes
Free API plans have daily limits (Alpha Vantage: 25 requests per day on the free plan), so avoid running the program many times in a row.
If the price changed by less than 5%, the program sends nothing. This is normal.
The original course uses Twilio for messages. This version uses a Telegram bot instead, because a free Twilio trial could not send custom text.
