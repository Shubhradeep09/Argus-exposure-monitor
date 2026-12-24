"""Check what a visitor typed and turn it into a watchlist."""
import ipaddress
import re

DOMAIN = re.compile(r"(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")

def clean_domain(value):
    value = re.sub(r"^https?://", "", value.strip().lower())
    value = value.split("/")[0].removeprefix("www.")
    return value if DOMAIN.fullmatch(value) else None

def build_watch(name, domain, email_domain, alert_email, ip_text, software_text):
    errors = []
    if not name.strip():
        errors.append("Enter the company name.")
    site, mail = clean_domain(domain), clean_domain(email_domain)
    if not site:
        errors.append("Enter a valid website domain, such as examplefinance.in.")
    if not mail:
        errors.append("Enter a valid email domain, such as examplefinance.in.")
    user, _, host = alert_email.strip().partition("@")
    if not user or not clean_domain(host):
        errors.append("Enter a valid alert email.")

    ranges = []
    for item in re.split(r"[,\n]+", ip_text):
        if item.strip():
            try:
                ranges.append(str(ipaddress.ip_network(item.strip(), strict=False)))
            except ValueError:
                errors.append(f"Not a valid IP range: {item.strip()}")

    software = []
    for line in software_text.splitlines():
        if line.strip():
            vendor, _, product = (part.strip() for part in line.partition(","))
            if vendor and product:
                software.append({"vendor": vendor, "product": product})
            else:
                errors.append(f"Write software as Vendor, Product: {line.strip()}")

    watch = {"company": name.strip(), "domain": site, "email_domain": mail,
             "alert_email": alert_email.strip(), "ip_ranges": ranges, "software": software}
    return watch, errors
