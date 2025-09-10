#!/usr/bin/env python3
"""
DAILY CREDIT SPREAD FINDER
Automated pipeline for finding and analyzing credit spreads
"""
import subprocess
import time
import json
from datetime import datetime

def run_step(name, command, critical=True):
    """Run a pipeline step"""
    print(f"\n{'='*60}")
    print(f"STEP: {name}")
    print(f"{'='*60}")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"❌ ERROR in {name}")
        if critical:
            print("Pipeline stopped.")
            return False
    else:
        print(result.stdout[:500])  # Show first 500 chars
        print(f"✅ {name} complete")
    
    time.sleep(1)
    return True

def main():
    start_time = time.time()
    
    print("""
    ╔════════════════════════════════════════════╗
    ║  DAILY CREDIT SPREAD ANALYSIS PIPELINE    ║
    ║  Professional Grade with Real Calculations ║
    ╚════════════════════════════════════════════╝
    """)
    
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Pipeline steps
    steps = [
        ("1. Get GPT Stock Picks", "python3 call_gpt.py"),
        ("2. Get Real Stock Prices", "python3 get_real_prices.py"),
        ("3. Get Options Chains", "python3 get_options.py"),
        ("4. Professional Analysis", "python3 real_spread_analyzer.py"),
        ("5. GPT Trade Advisor", "python3 gpt_trade_advisor.py")
    ]
    
    # Run pipeline
    for name, command in steps:
        if not run_step(name, command):
            break
    
    # Summary
    elapsed = time.time() - start_time
    print(f"\n{'='*60}")
    print(f"PIPELINE COMPLETE in {elapsed:.1f} seconds")
    
    # Show results
    try:
        with open("professional_spreads.json", "r") as f:
            spreads = json.load(f)
        
        print(f"\n📊 RESULTS:")
        print(f"  Found {len(spreads)} quality spreads")
        
        if spreads:
            print(f"\n🏆 TOP 3 TRADES:")
            for i, s in enumerate(spreads[:3], 1):
                print(f"  {i}. {s['ticker']} ${s['short_strike']}/{s['long_strike']}")
                print(f"     PoP: {s['pop']}% | ROI: {s['roi']}%")
        
        print(f"\n📁 Check trade_advice.txt for entry/exit strategies")
    except:
        pass
    
    print(f"\n✅ Ready to trade!")

if __name__ == "__main__":
    main()
