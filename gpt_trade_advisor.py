import json
from openai import OpenAI
from keys import OPENAI_KEY

client = OpenAI(api_key=OPENAI_KEY)

# Load professional spreads
with open("professional_spreads.json", "r") as f:
    spreads = json.load(f)

# Take top 5
top_spreads = spreads[:5]

prompt = f"""Analyze these credit spreads and provide entry/exit strategies:

{json.dumps(top_spreads, indent=2)}

For each spread provide:
1. ENTER/WATCH/SKIP decision
2. Entry timing (market open, specific price levels)
3. Profit target (25%, 50%, or hold to expiry)
4. Stop loss level
5. Risk assessment based on catalyst

Be specific with price levels and percentages."""

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": prompt}]
)

advice = response.choices[0].message.content

print("GPT TRADE ADVISOR")
print("="*60)
print(advice)

# Save advice
with open("trade_advice.txt", "w") as f:
    f.write(advice)
