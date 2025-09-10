import json
import asyncio
from tastytrade import Session, DXLinkStreamer
from tastytrade.dxfeed import Summary
from login import TASTY_USER, TASTY_PASS

async def get_liquidity_data(sess, symbols):
    """Get open interest and volume for options"""
    liquidity = {}
    
    async with DXLinkStreamer(sess) as streamer:
        await streamer.subscribe(Summary, symbols)
        
        # Collect for 5 seconds
        for _ in range(50):
            try:
                summary = await asyncio.wait_for(streamer.get_event(Summary), timeout=0.1)
                if summary:
                    symbol = summary.event_symbol
                    liquidity[symbol] = {
                        'open_interest': int(summary.open_interest or 0),
                        'volume': int(summary.prev_day_volume or 0),
                        'liquid': (summary.open_interest or 0) > 100 and (summary.prev_day_volume or 0) > 50
                    }
            except:
                pass
    
    return liquidity

def calculate_liquidity_score(oi, volume, spread_pct):
    """Calculate 0-100 liquidity score"""
    score = 0
    
    # Open interest (40 points)
    if oi >= 1000:
        score += 40
    elif oi >= 500:
        score += 30
    elif oi >= 100:
        score += 20
    elif oi > 0:
        score += 10
    
    # Volume (30 points)
    if volume >= 500:
        score += 30
    elif volume >= 100:
        score += 20
    elif volume >= 50:
        score += 10
    
    # Spread (30 points)
    if spread_pct <= 2:
        score += 30
    elif spread_pct <= 5:
        score += 20
    elif spread_pct <= 10:
        score += 10
    
    return score

# Update existing spreads with liquidity
async def add_liquidity_to_spreads():
    print("Adding liquidity analysis...")
    
    sess = Session(TASTY_USER, TASTY_PASS)
    
    # Load spreads
    with open("professional_spreads.json", "r") as f:
        spreads = json.load(f)
    
    # Get all option symbols
    symbols = []
    for s in spreads:
        # Add fake symbols for now (would need real streamer symbols)
        symbols.append(f"{s['ticker']}")
    
    # Get liquidity data
    liquidity_data = await get_liquidity_data(sess, symbols)
    
    # Add to spreads
    for spread in spreads:
        # Calculate spread percentage
        spread_pct = (spread['net_credit'] / spread['short_strike']) * 100
        
        # Get liquidity for this spread's options
        oi = liquidity_data.get(spread['ticker'], {}).get('open_interest', 0)
        vol = liquidity_data.get(spread['ticker'], {}).get('volume', 0)
        
        # Calculate score
        spread['liquidity_score'] = calculate_liquidity_score(oi, vol, spread_pct)
        spread['open_interest'] = oi
        spread['volume'] = vol
        spread['liquid'] = spread['liquidity_score'] >= 50
    
    # Re-sort by combined score
    for spread in spreads:
        spread['combined_score'] = spread['score'] * 0.7 + spread['liquidity_score'] * 0.3
    
    spreads.sort(key=lambda x: x['combined_score'], reverse=True)
    
    # Save updated spreads
    with open("professional_spreads_with_liquidity.json", "w") as f:
        json.dump(spreads, f, indent=2)
    
    print(f"Updated {len(spreads)} spreads with liquidity scores")
    return spreads

if __name__ == "__main__":
    asyncio.run(add_liquidity_to_spreads())
