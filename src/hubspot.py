import os
import requests

URL = "https://api.hubapi.com/crm/v3/objects/contacts"


def send_to_hubspot(lead, score, tier):
    token = os.getenv("HUBSPOT_TOKEN")
    first, _, last = lead["name"].partition(" ")
    if not token:
        return "dry-run (no HUBSPOT_TOKEN)"
    payload = {"properties": {
        "email": lead["email"],
        "firstname": first,
        "lastname": last,
        "company": lead.get("company", ""),
    }}
    r = requests.post(URL, json=payload,
                      headers={"Authorization": f"Bearer {token}"}, timeout=15)
    if r.status_code == 409:
        return "already exists"
    r.raise_for_status()
    return f"created id={r.json()['id']}"
