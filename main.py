import requests
from bs4 import BeautifulSoup
import time

def fetch_page(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    else:
        print(f'Error: {response.status_code}')
        return None

def parse_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    return soup

def get_stock_price(ticker):
    url = f'https://finance.yahoo.com/quote{ticker}'
    html = fetch_page(url)
    if not html:
        return None

    soup = parse_html(html)
    price_tag = soup.fimd("fin-streamer", {"data-symbol": ticker, "data-field": "regularMarketPrice"})
    if price_tag:
        return price_tag.text
    else:
        print(f'Stock price not found for {ticker}')
        return None

def track_stock_price(ticker, interval=60):
    while True:
        price = get_stock_price(ticker)
        if price:
            print(f'Stock price for {ticker}: {price}')
        time.sleep(interval)

def main():
    print("Welcome to Stock Price Tracker!")
    ticker = input('Enter stock ticker: ').upper()
    interval = int(input('Enter interval: '))
    print(f"Tracking price for {ticker}: {interval} seconds... ")
    track_stock_price(ticker, interval)

if __name__ == '__main__':
    main()


