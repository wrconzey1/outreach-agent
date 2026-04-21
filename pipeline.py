import json
import os
from agent1_sourcer import find_leads_from_search, score_and_filter
from agent2_writer import process_leads

RESULTS_FILE = "leads.json"

def run_pipeline():
    print("=" * 50)
    print("  OUTREACH PIPELINE — STARTING")
    print("=" * 50)

    # Agent 1 — find and score leads
    raw_leads = find_leads_from_search()
    scored_leads = score_and_filter(raw_leads)

    if not scored_leads:
        print("❌ No leads passed scoring. Try again.")
        return

    # Agent 2 — research each lead and write emails
    final_leads = process_leads(scored_leads)

    # Load existing leads if any, append new ones
    existing = []
    if os.path.exists(RESULTS_FILE):
        with open(RESULTS_FILE, "r") as f:
            existing = json.load(f)

    all_leads = existing + final_leads

    with open(RESULTS_FILE, "w") as f:
        json.dump(all_leads, f, indent=2)

    print("=" * 50)
    print(f"  DONE — {len(final_leads)} leads ready for review")
    print(f"  Open your dashboard: http://localhost:5000")
    print("=" * 50)


if __name__ == "__main__":
    run_pipeline()
