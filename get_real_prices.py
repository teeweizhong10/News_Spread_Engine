import asyncio
from tastytrade import Session, DXLinkStreamer
from tastytrade.dxfeed import Quote
from login import TASTY_USER, TASTY_PASS
from stocks import STOCKS
import json

async def get_quotes():
    sess = Session(TASTY_USER, TASTY_PASS)
    async with DXLinkStreamer(sess) as streamer:
        await streamer.subscribe(Quote, STOCKS)
        quotes = {}
        
        # Collect for 5 seconds
        for _ in range(50):
            try:
                quote = await asyncio.wait_for(streamer.get_event(Quote), timeout=0.1)
                if quote:
                    symbol = quote.event_symbol
                    bid = float(quote.bid_price or 0)
                    ask = float(quote.ask_price or 0)
                    if bid > 0 and ask > 0:
                        quotes[symbol] = (bid + ask) / 2
                        print(f"{symbol}: ${quotes[symbol]:.2f}")
            except:
                pass
        
        return quotes

prices = asyncio.run(get_quotes())

with open("real_prices.json", "w") as f:
    json.dump(prices, f, indent=2)

print(f"\nGot {len(prices)} REAL prices")
