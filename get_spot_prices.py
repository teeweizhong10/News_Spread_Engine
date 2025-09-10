from tastytrade import Session
from tastytrade.instruments import Equity
from login import TASTY_USER, TASTY_PASS
from stocks import STOCKS
import json

sess = Session(TASTY_USER, TASTY_PASS)
prices = {}

for ticker in STOCKS:
    try:
        equity = Equity.get_equity(sess, ticker)
        prices[ticker] = float(equity.streamer_symbol.replace('.', ''))  # Basic price
        print(f"{ticker}: ${prices[ticker]}")
    except:
        prices[ticker] = 100  # Default if fails
        print(f"{ticker}: Using default $100")

with open("spot_prices.json", "w") as f:
    json.dump(prices, f, indent=2)

print(f"\nSaved {len(prices)} prices")
