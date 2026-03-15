import json
import os
from dataclasses import asdict
from datetime import datetime
import pytz
from dotenv import load_dotenv
from massive import RESTClient

load_dotenv()

def main():
    client = RESTClient(api_key=os.getenv("API_KEY"))

    ticker = "AAPL"

    et = pytz.timezone("America/New_York")

    # List Aggregates (Bars) - full day
    aggs = []
    for a in client.list_aggs(ticker=ticker, multiplier=15, timespan="minute", from_="2025-01-02", to="2025-01-02", limit=50000):
        aggs.append(a)

    print(json.dumps([asdict(a) for a in aggs], indent=2))

    # List Aggregates (Bars) - specific time window (11:00-11:15 ET)
    from_ = et.localize(datetime(2025, 1, 2, 11, 0, 0))
    to = et.localize(datetime(2025, 1, 2, 11, 15, 0))

    aggs_11am = []
    for a in client.list_aggs(ticker=ticker, multiplier=15, timespan="minute", from_=from_, to=to):
        aggs_11am.append(a)

    print(json.dumps([asdict(a) for a in aggs_11am], indent=2))

   


if __name__ == "__main__":
    main()
