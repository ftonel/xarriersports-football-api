"""
XarrieR Sports Football Data API (v1) — Python Live Matches Example
Get your free independent API key at: https://www.xarriersports.com/api-merkezi

Usage:
    export XARRIER_API_KEY="xrs_live_your_key_here"
    python examples/live_matches.py
"""

import os
import sys
import requests

API_KEY = os.environ.get("XARRIER_API_KEY", "").strip()
if not API_KEY:
    print("Set XARRIER_API_KEY first. Get a free key at https://www.xarriersports.com/api-merkezi")
    sys.exit(1)

BASE_URL = "https://www.xarriersports.com"


def main():
    resp = requests.get(
        f"{BASE_URL}/api/v1/matches",
        params={"limit": 10},
        headers={"X-API-Key": API_KEY},
        timeout=15,
    )
    resp.raise_for_status()
    payload = resp.json()

    print(f"XarrieR Sports API v1 — Matches ({payload.get('date')})")
    print(f"Remaining quota: {payload.get('rateLimit')}\n")

    for m in payload.get("data", []):
        home = m["home"]["name"]
        away = m["away"]["name"]
        score = f"{m['home']['score']}-{m['away']['score']}" if m["home"]["score"] is not None else m["startTime"]
        xg = m.get("summary", {}).get("xG", {})
        print(f"[{m['league']['name']}] {home} {score} {away} | xG: {xg.get('home', '-')}-{xg.get('away', '-')}")


if __name__ == "__main__":
    main()
