import json
import random

# Load spreads
with open("spreads.json", "r") as f:
    spreads = json.load(f)

# Add fake scores for now (will add real math later)
for spread in spreads:
    spread["pop"] = random.randint(60, 85)  # Probability of profit
    spread["roi"] = random.randint(15, 45)  # Return on investment
    spread["score"] = spread["pop"] * 0.6 + spread["roi"] * 0.4

# Sort by score
spreads.sort(key=lambda x: x["score"], reverse=True)

print("\nTOP 5 CREDIT SPREADS:")
print("-" * 50)
for i, spread in enumerate(spreads[:5], 1):
    print(f"{i}. {spread['ticker']} {spread['type']}")
    print(f"   Strike: ${spread['strike']:.0f}")
    print(f"   PoP: {spread['pop']}% | ROI: {spread['roi']}%")
    print(f"   Score: {spread['score']:.1f}")
    print()

# Save ranked spreads
with open("ranked_spreads.json", "w") as f:
    json.dump(spreads, f, indent=2)
