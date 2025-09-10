import json
import subprocess
import time

def run_step(name, command):
    print(f"\n{'='*50}")
    print(f"STEP: {name}")
    print(f"{'='*50}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR: {result.stderr}")
        return False
    print(result.stdout)
    return True

# Pipeline steps
steps = [
    ("1. Get GPT Stock Picks", "python3 call_gpt.py"),
    ("2. Get Real Stock Prices", "python3 get_real_prices.py"),
    ("3. Get Options Chains", "python3 get_options.py"),
    ("4. Calculate Spreads", "python3 calculate_spreads.py"),
    ("5. Rank Spreads", "python3 rank_spreads.py")
]

print("AUTOMATED CREDIT SPREAD PIPELINE")
print("="*50)

for name, command in steps:
    if not run_step(name, command):
        print(f"Pipeline failed at: {name}")
        break
    time.sleep(1)

print("\nPIPELINE COMPLETE")
print("Check ranked_spreads.json for results")
