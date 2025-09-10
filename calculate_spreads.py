import json
from tastytrade import Session
from tastytrade.instruments import get_option_chain
from login import TASTY_USER, TASTY_PASS
from stocks import STOCKS

sess = Session(TASTY_USER, TASTY_PASS)

spreads = []

for ticker in STOCKS:  # Test with first 5
    print(f"Calculating spreads for {ticker}...")
    try:
        chain = get_option_chain(sess, ticker)
        for exp_date, options in chain.items():
            # Find ATM strike
            for opt in options[:10]:  # Sample first 10
                if opt.option_type.value == "P":  # Put option
                    spreads.append({
                        "ticker": ticker,
                        "type": "Bull Put",
                        "strike": float(opt.strike_price),
                        "expiration": str(exp_date)
                    })
                    break
            break
    except:
        pass

print(f"Found {len(spreads)} potential spreads")

with open("spreads.json", "w") as f:
    json.dump(spreads, f, indent=2)
