import os
from dotenv import load_dotenv
from massive import RESTClient

load_dotenv()

def main():
    client = RESTClient(api_key=os.getenv("API_KEY"))

    ticker = "AAPL"

    # List Aggregates (Bars)
    aggs = []
    for a in client.list_aggs(ticker=ticker, multiplier=1, timespan="minute", from_="2025-01-01", to="2025-01-02", limit=50000):
        aggs.append(a)

    print(aggs)

    # Get Last Trade (requires paid plan)
    # trade = client.get_last_trade(ticker=ticker)
    # print(trade)

    # List Trades (requires paid plan)
    # trades = client.list_trades(ticker=ticker, timestamp="2025-01-06")
    # for trade in trades:
    #     print(trade)

    # Get Last Quote (requires paid plan)
    # quote = client.get_last_quote(ticker=ticker)
    # print(quote)

    # List Quotes (requires paid plan)
    # quotes = client.list_quotes(ticker=ticker, timestamp="2025-01-06")
    # for quote in quotes:
    #     print(quote)


if __name__ == "__main__":
    main()
