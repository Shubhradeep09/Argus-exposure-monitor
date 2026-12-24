import ipaddress
import re

AWS_KEY = re.compile(r"\bAKIA[0-9A-Z]{16}\b")
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

def mask(value):
    return value[:4] + "*" * (len(value) - 4)

def finding(source, kind, severity, detail, location, action):
    return dict(source=source, kind=kind, severity=severity,
                detail=detail, location=location, action=action)

def scan_text(text, location, watch, source):
    """Find secrets and company assets in a piece of text. Secrets are masked."""
    results = []
    domain = re.escape(watch["email_domain"])
    mentions = re.search(rf"(?<![\w-]){domain}(?![\w-])", text, re.I)
    for key in set(AWS_KEY.findall(text)):
        results.append(finding(source, "AWS access key", "critical" if mentions else "high",
                               mask(key), location, "Disable and replace this key now"))
    for name in set(re.findall(rf"([\w.+-]+)@{domain}(?![\w-])", text, re.I)):
        results.append(finding(source, "Company email", "medium",
                               f"{name[:2]}***@{watch['email_domain']}", location,
                               "Check the account and reset its password"))
    nets = [ipaddress.ip_network(n) for n in watch["ip_ranges"]]
    for raw in set(IPV4.findall(text)):
        try:
            ip = ipaddress.ip_address(raw)
        except ValueError:
            continue
        if any(ip in n for n in nets):
            results.append(finding(source, "Company IP address", "medium", raw, location,
                                   "Check why this address is public"))
    return results
