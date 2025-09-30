import os
import requests
from dotenv import load_dotenv

load_dotenv()

WAPPALYZER_API_KEY = os.getenv("WAPPALYZER_API_KEY")
WAPPALYZER_URL = "https://api.wappalyzer.com/v2/lookup/"

def lookup_technologies(domain: str):
    """Call Wappalyzer API and return detected technologies."""
    if not WAPPALYZER_API_KEY:
        raise ValueError("WAPPALYZER_API_KEY not set in environment.")

    headers = {"x-api-key": WAPPALYZER_API_KEY}
    params = {"urls": domain}

    response = requests.get(WAPPALYZER_URL, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"Wappalyzer API error: {response.status_code} {response.text}")

    data = response.json()
    results = []

    try:
        for app in data.get(domain, []):
            results.append({
                "name": app.get("name"),
                "categories": [c.get("name") for c in app.get("categories", [])]
            })
    except Exception:
        pass

    return results
