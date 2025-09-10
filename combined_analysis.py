import json
from datetime import datetime

# Load spreads and edge reasons
with open("professional_spreads.json", "r") as f:
    spreads = json.load(f)

from stocks import EDGE_REASON

print("\n" + "="*100)
print(f"CREDIT SPREAD ANALYSIS WITH CATALYSTS - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
print("="*100)

# Header
print(f"{'#':<3} {'Ticker':<6} {'Strikes':<12} {'PoP%':<6} {'ROI%':<6} {'ACTION':<8} {'CATALYST/EDGE':<50}")
print("-"*100)

for i, s in enumerate(spreads, 1):
    # Determine action
    if s['pop'] > 75 and s['roi'] > 15:
        action = "ENTER"
    elif s['pop'] > 70:
        action = "WATCH"
    else:
        action = "SKIP"
    
    # Get catalyst
    catalyst = EDGE_REASON.get(s['ticker'], "No catalyst")[:47]  # Truncate if too long
    
    # Format strikes
    strikes = f"${s['short_strike']:.0f}/${s['long_strike']:.0f}"
    
    # Print row
    print(f"{i:<3} {s['ticker']:<6} {strikes:<12} {s['pop']:<6.1f} {s['roi']:<6.1f} {action:<8} {catalyst:<50}")

print("-"*100)

# Show entry/exit rules for ENTER trades
enter_trades = [s for s in spreads if s['pop'] > 75 and s['roi'] > 15]
if enter_trades:
    print("\nENTRY INSTRUCTIONS:")
    for s in enter_trades:
        print(f"  {s['ticker']} ${s['short_strike']:.0f}/${s['long_strike']:.0f}: Enter at market open, exit at 50% profit (${s['net_credit']*0.5:.2f}) or 2x loss (${s['net_credit']*2:.2f})")

print("\n" + "="*100)

# Save to file
with open("combined_rankings.txt", "w") as f:
    f.write(f"CREDIT SPREAD ANALYSIS WITH CATALYSTS - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
    f.write("="*100 + "\n\n")
    
    f.write(f"{'#':<3} {'Ticker':<6} {'Strikes':<12} {'PoP%':<6} {'ROI%':<6} {'ACTION':<8} {'CATALYST/EDGE':<50}\n")
    f.write("-"*100 + "\n")
    
    for i, s in enumerate(spreads, 1):
        action = "ENTER" if s['pop']>75 and s['roi']>15 else "WATCH" if s['pop']>70 else "SKIP"
        catalyst = EDGE_REASON.get(s['ticker'], "No catalyst")[:47]
        strikes = f"${s['short_strike']:.0f}/${s['long_strike']:.0f}"
        f.write(f"{i:<3} {s['ticker']:<6} {strikes:<12} {s['pop']:<6.1f} {s['roi']:<6.1f} {action:<8} {catalyst:<50}\n")
    
    f.write("-"*100 + "\n\n")
    
    if enter_trades:
        f.write("ENTRY INSTRUCTIONS:\n")
        for s in enter_trades:
            f.write(f"  {s['ticker']} ${s['short_strike']:.0f}/${s['long_strike']:.0f}: Enter at market open, exit at 50% profit (${s['net_credit']*0.5:.2f}) or 2x loss (${s['net_credit']*2:.2f})\n")

print("Saved to combined_rankings.txt")
