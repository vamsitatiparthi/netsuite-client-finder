import os
import requests
from dotenv import load_dotenv

load_dotenv()

BUILTWITH_API_KEY = os.getenv("BUILTWITH_API_KEY")
BUILTWITH_URL = "https://api.builtwith.com/v21/api.json"

def lookup_technologies(domain: str):
    """Call BuiltWith API and return detected technologies."""
    if not BUILTWITH_API_KEY:
        raise ValueError("BUILTWITH_API_KEY not set in environment.")

    params = {
        "KEY": BUILTWITH_API_KEY,
        "LOOKUP": domain
    }

    response = requests.get(BUILTWITH_URL, params=params)
    if response.status_code != 200:
        raise Exception(f"BuiltWith API error: {response.status_code} {response.text}")

    data = response.json()
    results = []

    try:
        for tech in data.get("Results", [])[0].get("Result", {}).get("Paths", []):
            for app in tech.get("Technologies", []):
                results.append({
                    "name": app.get("Name"),
                    "tag": app.get("Tag"),
                    "categories": [c.get("Name") for c in app.get("Categories", [])]
                })
    except Exception:
        pass

    return results
