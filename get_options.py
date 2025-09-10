from tastytrade import Session
from tastytrade.instruments import get_option_chain
from login import TASTY_USER, TASTY_PASS
from stocks import STOCKS
import json

print("Connecting to TastyTrade...")
sess = Session(TASTY_USER, TASTY_PASS)

options_data = {}

for ticker in STOCKS:
    print(f"Getting options for {ticker}...")
    try:
        chain = get_option_chain(sess, ticker)
        if chain:
            # Get first expiration with 30-45 DTE
            for exp_date, options in chain.items():
                options_data[ticker] = {
                    "expiration": str(exp_date),
                    "contracts": len(options)
                }
                break
    except:
        print(f"  Failed for {ticker}")

print(f"Got data for {len(options_data)} stocks")

with open("options_data.json", "w") as f:
    json.dump(options_data, f, indent=2)
