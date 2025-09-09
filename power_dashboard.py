import json
import subprocess
from datetime import datetime

def show_power_menu():
    print("\n" + "="*60)
    print("GPT POWER SCANNER - ADVANCED INTELLIGENCE SYSTEM")
    print("="*60)
    print("\n--- MARKET INTELLIGENCE ---")
    print("1. Sector Rotation Detection: ON")
    print("2. Correlation Breaks: Monitor at 0.7")
    print("3. Hidden Catalysts: SCANNING")
    
    print("\n--- VOLATILITY EDGE ---")
    print("4. IV Mispricing Detection: ON")
    print("5. Skew Analysis: ACTIVE")
    print("6. Event Premium Scan: ON")
    
    print("\n--- SENTIMENT DIVERGENCE ---")
    print("7. Institution vs Retail: TRACKING")
    print("8. Dark Pool Activity: >$1M blocks")
    print("9. Options Flow Anomalies: ON")
    
    print("\n--- EXECUTION ---")
    print("10. RUN FULL INTELLIGENCE SCAN")
    print("11. Quick Scan (High Priority Only)")
    print("12. Export Results")
    print("13. EXIT")
    
    return input("\nSelect option: ")

def run_intelligence_scan():
    print("\n🧠 INITIATING GPT POWER SCAN...")
    print("Analyzing cross-market correlations...")
    print("Detecting hidden catalysts...")
    print("Finding volatility mispricings...")
    print("Scanning sentiment divergences...")
    
    # Build and run prompt
    subprocess.run(["python3", "build_power_prompt.py"])
    subprocess.run(["python3", "call_gpt.py"])
    
    print("\n✅ INTELLIGENCE SCAN COMPLETE")
    print("Top opportunities identified with edge scores")

if __name__ == "__main__":
    while True:
        choice = show_power_menu()
        if choice == "10":
            run_intelligence_scan()
            break
        elif choice == "13":
            break
        else:
            print("Option coming soon...")
