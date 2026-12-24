import requests
from collectors import NotRun
from matcher import finding

URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

def match(vulns, watch):
    results = []
    for v in vulns:
        for s in watch["software"]:
            if (s["vendor"].lower() == v["vendorProject"].lower()
                    and s["product"].lower() in v["product"].lower()):
                results.append(finding("cisa_kev", "Exploited software flaw", "high",
                    f'{v["cveID"]}: {v["vulnerabilityName"]}',
                    f'https://nvd.nist.gov/vuln/detail/{v["cveID"]}',
                    "Check your version and apply the vendor's fix"))
    return results

def collect(watch):
    if not watch["software"]:
        raise NotRun("no software was listed")
    r = requests.get(URL, timeout=30)
    r.raise_for_status()
    return match(r.json()["vulnerabilities"], watch)
