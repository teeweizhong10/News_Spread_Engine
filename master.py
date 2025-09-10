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
        if result.stderr:
            print(result.stderr[:500])
        if critical:
            print("Pipeline stopped.")
            return False
    else:
        # Show more of the output, but still limit it
        output_lines = result.stdout.split('\n')
        # Show first 20 lines or all if less
        for line in output_lines[:20]:
            if line.strip():
                print(line)
        if len(output_lines) > 20:
            print(f"... ({len(output_lines)-20} more lines)")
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
        ("5. Final Rankings", "python3 combined_analysis.py")
    ]
    
    # Run pipeline
    for name, command in steps:
        if not run_step(name, command):
            break
    
    # Summary
    elapsed = time.time() - start_time
    print(f"\n{'='*60}")
    print(f"PIPELINE COMPLETE in {elapsed:.1f} seconds")
    
    # Show final summary
    try:
        with open("combined_rankings.txt", "r") as f:
            print("\nFINAL OUTPUT:")
            print(f.read())
    except:
        print("Check combined_rankings.txt for results")
    
    print(f"\n✅ Ready to trade!")

if __name__ == "__main__":
    main()
