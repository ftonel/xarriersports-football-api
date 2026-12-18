#!/usr/bin/env bash
# XarrieR Sports Football Data API (v1) — cURL Quickstart
# Get your free API key: https://www.xarriersports.com/api-merkezi

API_KEY="${XARRIER_API_KEY:-xrs_live_YOUR_API_KEY}"

echo "--- API Status ---"
curl -sS -H "X-API-Key: $API_KEY" "https://www.xarriersports.com/api/v1/status"
echo ""

echo "--- Today's Matches (Top 5) ---"
curl -sS -H "X-API-Key: $API_KEY" "https://www.xarriersports.com/api/v1/matches?limit=5"
echo ""

echo "--- Trendyol Süper Lig Standings ---"
curl -sS -H "X-API-Key: $API_KEY" "https://www.xarriersports.com/api/v1/standings?league=tur.1"
echo ""
