import csv
import json
from pathlib import Path

from dotenv import load_dotenv

from scoring import score_lead
from hubspot import send_to_hubspot
from notify import send_alert

src/ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def main():
    leads = json.loads((ROOT / "data" / "leads.json").read_text())
    rows = []
    for lead in leads:
        score, tier, reasons = score_lead(lead)
        try:
            crm = send_to_hubspot(lead, score, tier)
        except Exception as e:
            crm = f"ERROR: {e}"
        print(f"{lead['name']:<14} score={score:<3} {tier:<5} HubSpot: {crm}")
        if tier == "HOT":
            send_alert(f"HOT lead: {lead['name']} ({lead['company']}) score {score} - {reasons}")
        rows.append({"name": lead["name"], "email": lead["email"], "company": lead["company"],
                     "score": score, "tier": tier, "reasons": reasons, "hubspot": crm})

    out = ROOT / "output" / "scored_leads.csv"
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
