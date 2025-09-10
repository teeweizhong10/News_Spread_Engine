import json
from openai import OpenAI
from keys import OPENAI_KEY
from datetime import datetime

client = OpenAI(api_key=OPENAI_KEY)

# Load professional spreads
with open("professional_spreads.json", "r") as f:
    spreads = json.load(f)

# Take top 5
top_spreads = spreads[:5] if len(spreads) >= 5 else spreads

# Create simple, clear output
output = f"""
TRADE DECISIONS - {datetime.now().strftime('%Y-%m-%d %H:%M')}
{'='*80}

"""

for i, s in enumerate(top_spreads, 1):
    decision = "ENTER" if s['pop'] > 75 and s['roi'] > 15 else "WATCH" if s['pop'] > 70 else "SKIP"
    
    output += f"""
TRADE #{i}: {s['ticker']} {s['type']}
-----------------------------------------
STRIKES:     Sell ${s['short_strike']:.0f} / Buy ${s['long_strike']:.0f}
CREDIT:      ${s['net_credit']:.2f} per contract
MAX RISK:    ${s['max_loss']:.2f} per contract
WIN RATE:    {s['pop']:.1f}%
RETURN:      {s['roi']:.1f}%
DAYS LEFT:   {s['dte']} days
CATALYST:    {s.get('catalyst', 'None')}

DECISION:    {decision}

HOW TO ENTER:
1. SELL 1 {s['ticker']} ${s['short_strike']:.0f} {'Put' if 'Put' in s['type'] else 'Call'}
2. BUY 1 {s['ticker']} ${s['long_strike']:.0f} {'Put' if 'Put' in s['type'] else 'Call'}
3. Collect ${s['net_credit']:.2f} credit

MANAGE POSITION:
- Take profit: Close at ${s['net_credit']*0.5:.2f} profit (50% of max)
- Stop loss: Close if loss reaches ${s['net_credit']*2:.2f}
- Time exit: Close at {s['dte']-7} days remaining

"""

output += "="*80

print(output)

# Save to file
with open("trade_decisions.txt", "w") as f:
    f.write(output)

print("\nSaved to trade_decisions.txt")
