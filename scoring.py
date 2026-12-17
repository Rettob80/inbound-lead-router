FREE_DOMAINS = {"gmail.com", "yahoo.com", "outlook.com", "hotmail.com"}
TARGET_INDUSTRIES = {"SaaS", "Fintech", "Logistics"}
TARGET_COUNTRIES = {"Indonesia", "Singapore"}


def score_lead(lead):
    score = 0
    reasons = []
    domain = lead["email"].split("@")[-1].lower()

    if domain not in FREE_DOMAINS:
        score += 25
        reasons.append("business email")
    if lead.get("employees", 0) >= 50:
        score += 30
        reasons.append("50+ employees")
    if lead.get("industry") in TARGET_INDUSTRIES:
        score += 25
        reasons.append("target industry")
    if lead.get("country") in TARGET_COUNTRIES:
        score += 10
        reasons.append("target country")
    if any(k in lead.get("message", "").lower() for k in ["demo", "integrate", "automation"]):
        score += 10
        reasons.append("high-intent message")

    if score >= 70:
        tier = "HOT"
    elif score >= 40:
        tier = "WARM"
    else:
        tier = "COLD"
    return score, tier, ", ".join(reasons)
