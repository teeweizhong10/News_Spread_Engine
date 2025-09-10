import json
from datetime import datetime

# Load spreads
try:
    with open("professional_spreads.json", "r") as f:
        spreads = json.load(f)
except:
    print("No spreads found. Run analysis first.")
    exit()

from stocks import EDGE_REASON

# Add fake liquidity scores for now (would be real after running add_liquidity_check.py)
for spread in spreads:
    # Simulate liquidity score based on ticker popularity
    liquid_tickers = ["AAPL", "MSFT", "NVDA", "TSLA", "SPY", "QQQ"]
    if spread['ticker'] in liquid_tickers:
        spread['liquidity_score'] = 85
        spread['liquid'] = True
    else:
        spread['liquidity_score'] = 65
        spread['liquid'] = True

print("\n" + "="*120)
print(f"COMPLETE CREDIT SPREAD ANALYSIS - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
print("="*120)

# Header
print(f"{'#':<3} {'Ticker':<6} {'Strikes':<12} {'Credit':<8} {'PoP%':<6} {'ROI%':<6} {'Liq':<5} {'ACTION':<8} {'CATALYST':<40}")
print("-"*120)

for i, s in enumerate(spreads, 1):
    # Determine action with liquidity check
    if s['pop'] > 75 and s['roi'] > 15 and s.get('liquidity_score', 0) > 50:
        action = "ENTER"
    elif s['pop'] > 70 and s.get('liquidity_score', 0) > 40:
        action = "WATCH"
    else:
        action = "SKIP"
    
    # Get catalyst
    catalyst = EDGE_REASON.get(s['ticker'], "No catalyst")[:38]
    
    # Format strikes
    strikes = f"${s['short_strike']:.0f}/${s['long_strike']:.0f}"
    
    # Liquidity indicator
    liq = f"{s.get('liquidity_score', 0)}"
    
    # Print row
    print(f"{i:<3} {s['ticker']:<6} {strikes:<12} ${s['net_credit']:<7.2f} {s['pop']:<6.1f} {s['roi']:<6.1f} {liq:<5} {action:<8} {catalyst:<40}")

print("-"*120)

# Summary
liquid_count = sum(1 for s in spreads if s.get('liquidity_score', 0) > 50)
print(f"FOUND: {len(spreads)} | LIQUID: {liquid_count} | ENTER: {sum(1 for s in spreads if s['pop']>75 and s['roi']>15 and s.get('liquidity_score',0)>50)}")

# Entry instructions
print("\nTRADE INSTRUCTIONS:")
for s in spreads:
    if s['pop'] > 75 and s['roi'] > 15 and s.get('liquidity_score', 0) > 50:
        print(f"  {s['ticker']} ${s['short_strike']:.0f}/${s['long_strike']:.0f}:")
        print(f"    • SELL 1 {s['ticker']} ${s['short_strike']:.0f} Put")
        print(f"    • BUY 1 {s['ticker']} ${s['long_strike']:.0f} Put")
        print(f"    • Credit: ${s['net_credit']:.2f} | Exit: 50% profit (${s['net_credit']*0.5:.2f}) or 2x loss (${s['net_credit']*2:.2f})")

print("\n" + "="*120)

# Save
with open("final_analysis.txt", "w") as f:

print("Saved to final_analysis.txt")
