import re
from urllib.parse import urlparse

URGENT_TERMS = ["urgent", "immediately", "suspended", "expire", "verify now", "act now", "within 24 hours"]
CREDENTIAL_TERMS = ["password", "login", "log in", "verify your account", "credentials", "otp", "one-time password"]
MONEY_TERMS = ["payment", "bank account", "refund", "gift card", "wire transfer", "invoice"]

def analyze_indicators(text: str) -> list[str]:
    lowered = text.lower()
    findings = []
    if any(term in lowered for term in URGENT_TERMS):
        findings.append("Urgency or account-pressure language detected.")
    if any(term in lowered for term in CREDENTIAL_TERMS):
        findings.append("Language requesting account access or credentials detected.")
    if any(term in lowered for term in MONEY_TERMS):
        findings.append("Financial or payment-related wording detected.")
    urls = re.findall(r'https?://\S+|www\.\S+', text, flags=re.IGNORECASE)
    if urls:
        findings.append(f"Contains {len(urls)} URL(s); inspect each destination carefully.")
        for raw in urls[:5]:
            cleaned = raw.rstrip(".,);]")
            candidate = cleaned if cleaned.lower().startswith("http") else "http://" + cleaned
            host = urlparse(candidate).hostname or ""
            if host:
                if re.search(r'\\d{1,3}(?:\\.\\d{1,3}){3}', host):
                    findings.append(f"URL uses an IP-address host: {host}")
                if host.count("-") >= 2:
                    findings.append(f"URL host contains multiple hyphens: {host}")
                if len(host) > 35:
                    findings.append(f"Unusually long URL host: {host}")
    if "@" in text and urls:
        findings.append("An @ character appears alongside URL content; review for misleading URL formatting.")
    return findings
