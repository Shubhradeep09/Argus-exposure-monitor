import os
import requests
from collectors import NotRun
from matcher import scan_text

def collect(watch):
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise NotRun("set the GITHUB_TOKEN environment variable to enable it")
    headers = {"Authorization": f"Bearer {token}",
               "Accept": "application/vnd.github.text-match+json"}
    r = requests.get("https://api.github.com/search/code", headers=headers, timeout=30,
                     params={"q": f'"{watch["domain"]}"', "per_page": 30})
    r.raise_for_status()
    results = []
    for item in r.json()["items"]:
        text = "\n".join(m["fragment"] for m in item.get("text_matches", []))
        results += scan_text(text, item["html_url"], watch, "github")
    return results
