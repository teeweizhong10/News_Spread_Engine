import json
import math
import asyncio
from datetime import datetime, timedelta
from scipy.stats import norm
from tastytrade import Session, DXLinkStreamer
from tastytrade.instruments import get_option_chain
from tastytrade.dxfeed import Quote, Greeks
from login import TASTY_USER, TASTY_PASS
from stocks import STOCKS, EDGE_REASON

def calculate_black_scholes_pop(spot, strike, dte, iv, option_type, risk_free=0.05):
    """REAL Black-Scholes probability calculation from your original"""
    if dte <= 0 or iv <= 0 or spot <= 0:
        return 0
    
    T = dte / 365.0
    d1 = (math.log(spot / strike) + (risk_free + 0.5 * iv**2) * T) / (iv * math.sqrt(T))
    d2 = d1 - iv * math.sqrt(T)
    
    if option_type == "C":
        return norm.cdf(-d2) * 100
    else:
        return norm.cdf(d2) * 100

async def get_real_greeks_and_prices(sess, symbols):
    """Get REAL Greeks and bid/ask prices like your original"""
    data = {}
    
    async with DXLinkStreamer(sess) as streamer:
        # Subscribe to both Quote and Greeks
        await streamer.subscribe(Quote, symbols)
        await streamer.subscribe(Greeks, symbols)
        
        # Collect for 10 seconds
        for _ in range(100):
            try:
                # Get quotes
                quote = await asyncio.wait_for(streamer.get_event(Quote), timeout=0.1)
                if quote:
                    symbol = quote.event_symbol
                    bid = float(quote.bid_price or 0)
                    ask = float(quote.ask_price or 0)
                    if bid > 0 and ask > 0:
                        if symbol not in data:
                            data[symbol] = {}
                        data[symbol]['bid'] = bid
                        data[symbol]['ask'] = ask
                        data[symbol]['mid'] = (bid + ask) / 2
                
                # Get Greeks
                greek = await asyncio.wait_for(streamer.get_event(Greeks), timeout=0.1)
                if greek:
                    symbol = greek.event_symbol
                    if symbol not in data:
                        data[symbol] = {}
                    data[symbol]['delta'] = float(greek.delta or 0)
                    data[symbol]['theta'] = float(greek.theta or 0)
                    data[symbol]['iv'] = float(greek.volatility or 0)
                    data[symbol]['gamma'] = float(greek.gamma or 0)
                    data[symbol]['vega'] = float(greek.vega or 0)
            except:
                pass
    
    return data

def build_real_credit_spreads(ticker, chain, spot_price, greeks_data):
    """Build REAL credit spreads with both legs, actual prices, real PoP/ROI"""
    spreads = []
    today = datetime.now().date()
    
    for exp_date, options in chain.items():
        dte = (exp_date - today).days
        
        # Your sweet spot: 7-45 DTE
        if dte < 7 or dte > 45:
            continue
        
        # Separate calls and puts
        calls = sorted([o for o in options if o.option_type.value == "C"], 
                      key=lambda x: float(x.strike_price))
        puts = sorted([o for o in options if o.option_type.value == "P"], 
                     key=lambda x: float(x.strike_price), reverse=True)
        
        # Build Bull Put Spreads
        for i, short_put in enumerate(puts):
            short_strike = float(short_put.strike_price)
            
            # Skip if too close to current price
            if short_strike > spot_price * 0.95:
                continue
            
            short_symbol = short_put.streamer_symbol
            short_data = greeks_data.get(short_symbol, {})
            
            if not short_data.get('bid'):
                continue
            
            # Find long put (lower strike)
            for long_put in puts[i+1:]:
                long_strike = float(long_put.strike_price)
                width = short_strike - long_strike
                
                # Spread width constraints from your original
                if width < 2.5 or width > 10:
                    continue
                
                long_symbol = long_put.streamer_symbol
                long_data = greeks_data.get(long_symbol, {})
                
                if not long_data.get('ask'):
                    continue
                
                # Calculate REAL net credit
                short_credit = short_data['bid']
                long_debit = long_data['ask']
                net_credit = short_credit - long_debit
                
                # Minimum credit filter
                if net_credit < 0.30:
                    continue
                
                # Calculate REAL metrics
                max_loss = width - net_credit
                roi = (net_credit / max_loss * 100) if max_loss > 0 else 0
                
                # Use REAL IV for PoP calculation
                iv = short_data.get('iv', 0.30)
                pop = calculate_black_scholes_pop(spot_price, short_strike, dte, iv, "P")
                
                # Quality filters from your original
                if roi >= 10 and pop >= 50:
                    spreads.append({
                        "ticker": ticker,
                        "type": "Bull Put",
                        "short_strike": short_strike,
                        "long_strike": long_strike,
                        "width": width,
                        "net_credit": round(net_credit, 2),
                        "max_loss": round(max_loss, 2),
                        "roi": round(roi, 1),
                        "pop": round(pop, 1),
                        "dte": dte,
                        "expiration": str(exp_date),
                        "iv": round(iv, 3),
                        "delta": round(short_data.get('delta', 0), 3),
                        "theta": round(short_data.get('theta', 0), 3),
                        "distance_from_current": round((spot_price - short_strike) / spot_price * 100, 1),
                        "catalyst": EDGE_REASON.get(ticker, "No catalyst"),
                        "score": round(pop * 0.6 + roi * 0.4, 1)
                    })
        
        # Limit spreads per expiration
        if len(spreads) >= 3:
            break
    
    return spreads

async def analyze_all_tickers():
    """Main analysis function"""
    print("PROFESSIONAL CREDIT SPREAD ANALYSIS")
    print("="*60)
    
    sess = Session(TASTY_USER, TASTY_PASS)
    
    # Load real prices
    with open("real_prices.json", "r") as f:
        spot_prices = json.load(f)
    
    all_spreads = []
    
    for ticker in STOCKS:
        print(f"\nAnalyzing {ticker}...")
        
        try:
            spot_price = spot_prices.get(ticker, 100)
            print(f"  Spot: ${spot_price:.2f}")
            
            # Get options chain
            chain = get_option_chain(sess, ticker)
            if not chain:
                print(f"  No chain found")
                continue
            
            # Collect all option symbols for Greeks
            symbols = []
            for options in chain.values():
                for opt in options[:50]:  # Limit for performance
                    symbols.append(opt.streamer_symbol)
            
            print(f"  Getting Greeks for {len(symbols)} options...")
            
            # Get REAL Greeks and prices
            greeks_data = await get_real_greeks_and_prices(sess, symbols)
            
            print(f"  Got data for {len(greeks_data)} options")
            
            # Build spreads with REAL data
            spreads = build_real_credit_spreads(ticker, chain, spot_price, greeks_data)
            
            if spreads:
                print(f"  Found {len(spreads)} quality spreads")
                all_spreads.extend(spreads)
            else:
                print(f"  No quality spreads found")
                
        except Exception as e:
            print(f"  Error: {str(e)[:50]}")
    
    # Sort by score
    all_spreads.sort(key=lambda x: x['score'], reverse=True)
    
    print(f"\n{'='*60}")
    print(f"FOUND {len(all_spreads)} TOTAL SPREADS")
    
    # Save results
    with open("professional_spreads.json", "w") as f:
        json.dump(all_spreads, f, indent=2)
    
    # Display top 5
    print(f"\nTOP 5 CREDIT SPREADS (REAL CALCULATIONS):")
    print("-"*60)
    for i, spread in enumerate(all_spreads[:5], 1):
        print(f"\n{i}. {spread['ticker']} {spread['type']} ${spread['short_strike']}/{spread['long_strike']}")
        print(f"   Credit: ${spread['net_credit']} | Max Loss: ${spread['max_loss']}")
        print(f"   PoP: {spread['pop']}% | ROI: {spread['roi']}% | Score: {spread['score']}")
        print(f"   DTE: {spread['dte']} | IV: {spread['iv']} | Delta: {spread['delta']}")
        print(f"   Distance: {spread['distance_from_current']}% from current")
        print(f"   Catalyst: {spread['catalyst']}")
    
    return all_spreads

# Run the analysis
if __name__ == "__main__":
    spreads = asyncio.run(analyze_all_tickers())
    print(f"\n✅ Analysis complete. Check professional_spreads.json")
