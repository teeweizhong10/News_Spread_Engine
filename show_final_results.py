import json
from datetime import datetime

# Load the spreads
try:
    with open("professional_spreads.json", "r") as f:
        spreads = json.load(f)
except:
    print("No spreads found. Run analysis first.")
    exit()

print("\n" + "="*85)
print(f"CREDIT SPREAD RANKINGS - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
print("="*85)

# Header
print(f"{'#':<3} {'Ticker':<6} {'Type':<10} {'Strikes':<12} {'Credit':<8} {'PoP%':<6} {'ROI%':<6} {'DTE':<4} {'ACTION':<8}")
print("-"*85)

# Show all spreads
for i, s in enumerate(spreads, 1):
    # Determine action
    if s['pop'] > 75 and s['roi'] > 15:
        action = "ENTER"
    elif s['pop'] > 70:
        action = "WATCH"
    else:
        action = "SKIP"
    
    # Format strikes
    strikes = f"${s['short_strike']:.0f}/${s['long_strike']:.0f}"
    
    # Print row
    print(f"{i:<3} {s['ticker']:<6} {s['type']:<10} {strikes:<12} ${s['net_credit']:<7.2f} {s['pop']:<6.1f} {s['roi']:<6.1f} {s['dte']:<4} {action:<8}")

print("-"*85)
print(f"FOUND: {len(spreads)} spreads | ENTER: {sum(1 for s in spreads if s['pop']>75 and s['roi']>15)} | WATCH: {sum(1 for s in spreads if 70<s['pop']<=75)} | SKIP: {sum(1 for s in spreads if s['pop']<=70)}")
print("="*85)

# Save clean version
with open("final_rankings.txt", "w") as f:
    f.write(f"CREDIT SPREAD RANKINGS - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
    f.write("="*85 + "\n")
    f.write(f"{'#':<3} {'Ticker':<6} {'Type':<10} {'Strikes':<12} {'Credit':<8} {'PoP%':<6} {'ROI%':<6} {'DTE':<4} {'ACTION':<8}\n")
    f.write("-"*85 + "\n")
    
    for i, s in enumerate(spreads, 1):
        action = "ENTER" if s['pop']>75 and s['roi']>15 else "WATCH" if s['pop']>70 else "SKIP"
        strikes = f"${s['short_strike']:.0f}/${s['long_strike']:.0f}"
        f.write(f"{i:<3} {s['ticker']:<6} {s['type']:<10} {strikes:<12} ${s['net_credit']:<7.2f} {s['pop']:<6.1f} {s['roi']:<6.1f} {s['dte']:<4} {action:<8}\n")
    
    f.write("-"*85 + "\n")
    f.write(f"FOUND: {len(spreads)} | ENTER: {sum(1 for s in spreads if s['pop']>75 and s['roi']>15)} | WATCH: {sum(1 for s in spreads if 70<s['pop']<=75)} | SKIP: {sum(1 for s in spreads if s['pop']<=70)}\n")

print("\nSaved to final_rankings.txt")
