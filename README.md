# Inbound Lead Router

A small Python system that takes inbound leads, scores them, syncs them to HubSpot, and alerts sales on Telegram when a lead is hot.

## Flow

```
leads.json (form data) -> Python -> scoring -> HubSpot API -> Telegram alert -> scored_leads.csv
```

## Scoring rules (src/scoring.py)

| Rule | Points |
|---|---|
| Business email (not Gmail/Yahoo) | 25 |
| 50+ employees | 30 |
| Target industry | 25 |
| Target country | 10 |
| High-intent message | 10 |

HOT >= 70, WARM >= 40, otherwise COLD.

## Run

```bash
pip install -r requirements.txt
cp .env.example .env   # fill in your tokens (optional)
python src/main.py
```

Without tokens it runs in dry-run mode and only prints results.

## What this demonstrates

- Reading and handling JSON
- Calling the HubSpot REST API (contacts)
- Sending alerts through the Telegram Bot API
- Rule-based lead scoring and routing
- Error handling and a CSV audit output

## Screenshots

Add: HubSpot contact list, Telegram alert, terminal output.
