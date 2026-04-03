# Nexcred Solutions
# Tool: Master Pipeline Runner
# Version: 1.0
# Purpose: Run full screening + report generation in one command

import subprocess
import sys
import os
from datetime import date

def print_banner():
    print("\n" + "="*60)
    print("   NEXCRED SOLUTIONS — MASTER PIPELINE")
    print("   Section 29A Due Diligence Automation")
    print("="*60 + "\n")

def run_screening():
    print("[STEP 1 of 2] Running MCA Director Screening...")
    print("-"*60)

    script_path = "/Users/jainamshah/Desktop/NEXCRED SOLUTIONS/03_TOOLS/scripts/mca_research_tool.py"
    result = subprocess.run(
        [sys.executable, script_path],
        capture_output=False
    )

    if result.returncode != 0:
        print("\n[ERROR] Screening failed. Check your inputs and try again.")
        sys.exit(1)

    print("\n[STEP 1 COMPLETE] Screening data saved.")
    return True

def find_latest_json():
    reports_folder = "/Users/jainamshah/Desktop/NEXCRED SOLUTIONS/02_REPORTS/sample reports"
    files = [f for f in os.listdir(reports_folder) if f.endswith('.json')]

    if not files:
        print("[ERROR] No JSON file found. Screening may have failed.")
        sys.exit(1)

    files.sort(key=lambda x: os.path.getmtime(
        os.path.join(reports_folder, x)
    ), reverse=True)

    latest = os.path.join(reports_folder, files[0])
    print(f"\n[FOUND] Latest screening file: {files[0]}")
    return latest

def run_report(json_path):
    print("\n[STEP 2 of 2] Generating PDF Report...")
    print("-"*60)

    script_path = "/Users/jainamshah/Desktop/NEXCRED SOLUTIONS/03_TOOLS/scripts/report_generator.py"

    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "report_generator", script_path
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    output_path = module.generate_report(json_path)
    return output_path

def main():
    print_banner()

    print("This pipeline will:")
    print("  1. Run MCA director screening (you enter data manually)")
    print("  2. Automatically generate a branded PDF report")
    print("\nPress Enter to start or Ctrl+C to cancel...")
    input()

    run_screening()
    json_path = find_latest_json()
    output_path = run_report(json_path)

    print("\n" + "="*60)
    print("   PIPELINE COMPLETE")
    print(f"   Report saved to:")
    print(f"   {output_path}")
    print("="*60)
    print("\nYour Nexcred report is ready.\n")

if __name__ == "__main__":
    main()
