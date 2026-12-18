# XarrieR Sports — Free Football Data API (v1)

[![API Status](https://img.shields.io/badge/API-v1%20Operational-10b981?style=flat-square)](https://www.xarriersports.com/api-merkezi)
[![Coverage](https://img.shields.io/badge/Leagues-150%2B%20Global-0ea5e9?style=flat-square)](https://www.xarriersports.com/api-merkezi)
[![Free Tier](https://img.shields.io/badge/Free%20Tier-60%2Fhr%20%7C%20250%2Fday-f59e0b?style=flat-square)](https://www.xarriersports.com/api-merkezi)
[![License: MIT](https://img.shields.io/badge/License-MIT-6366f1?style=flat-square)](LICENSE)

Official developer starter kit, documentation, and runnable code examples for the **XarrieR Sports Football Data API (v1)** — providing **live scores, daily fixtures, official standings, and expected goals (xG) summaries across 150+ leagues** in clean, fast REST JSON.

> **Get Your Free Independent API Key:** [https://www.xarriersports.com/api-merkezi](https://www.xarriersports.com/api-merkezi)  
> Every registered XarrieR Sports member receives a dedicated `X-API-Key` for free in seconds.

---

## Features & Coverage

- **150+ Global Leagues & Tournaments:** UEFA Champions League, Premier League, La Liga, Serie A, Bundesliga, Ligue 1, Trendyol Süper Lig, Eredivisie, Liga Portugal, EFL Championship, and more.
- **Live Scores & Match Minutes:** Real-time match status (`LIVE`, `UPCOMING`, `FINISHED`), live scores, and match clock.
- **Expected Goals (xG) & Probabilities:** Home/Away/Total `xG`, `1X2`, `Over 2.5`, and `BTTS` summaries.
- **Official League Standings:** Up-to-date tables (`P`, `W`, `D`, `L`, `GF`, `GA`, `GD`, `PTS`) by league slug.
- **Edge-Cached & CORS-Ready:** Fast JSON responses with `X-RateLimit-*` headers.

---

## Authentication & Free Quotas

All `/api/v1/*` endpoints require a personal API key passed via the `X-API-Key` header (or `?api_key=` query parameter).

| Parameter | Free Member Tier |
| --- | --- |
| **Price** | Free (`$0` / `₺0`) |
| **Hourly Quota** | `60 requests / hour` (auto-resets every hour UTC) |
| **Daily Quota** | `250 requests / day` (auto-resets at 00:00 UTC) |
| **Format** | `application/json` (REST + CORS) |
| **Attribution** | `Data by XarrieR Sports (https://www.xarriersports.com)` |

Create your free account and generate your key at **[xarriersports.com/api-merkezi](https://www.xarriersports.com/api-merkezi)**.

---

## Endpoints

Base URL: `https://www.xarriersports.com`

| Method | Endpoint | Query Parameters | Description |
| --- | --- | --- | --- |
| `GET` | `/api/v1/matches` | `date=YYYY-MM-DD`, `status=LIVE\|UPCOMING\|FINISHED`, `league=tur.1`, `limit=50` | Daily fixtures, live scores, xG & probability summary |
| `GET` | `/api/v1/standings` | `league=tur.1` (`eng.1`, `esp.1`, `ita.1`, `ger.1`, `fra.1`, `uefa.champions`) | Official live league standings table |
| `GET` | `/api/v1/leagues` | — | Active leagues in today's schedule & match counts |
| `GET` | `/api/v1/status` | — | API health, today's match counts & your remaining quota |

---

## Quick Start

### cURL

```bash
curl -X GET "https://www.xarriersports.com/api/v1/matches?status=LIVE&limit=10" \
  -H "X-API-Key: xrs_live_YOUR_PERSONAL_API_KEY"
```

### JavaScript / Node.js (`examples/standings.js`)

```javascript
const res = await fetch("https://www.xarriersports.com/api/v1/standings?league=tur.1", {
  headers: { "X-API-Key": process.env.XARRIER_API_KEY },
});
const { data, rateLimit } = await res.json();
console.table(data.slice(0, 5));
console.log("Remaining quota:", rateLimit);
```

### Python (`examples/live_matches.py`)

```python
import os, requests

res = requests.get(
    "https://www.xarriersports.com/api/v1/matches",
    params={"status": "LIVE", "limit": 10},
    headers={"X-API-Key": os.environ["XARRIER_API_KEY"]},
    timeout=10,
)
payload = res.json()
for m in payload.get("data", []):
    print(f"{m['league']['name']} | {m['home']['name']} {m['home']['score']}-{m['away']['score']} {m['away']['name']}")
```

---

## Sample JSON Response (`/api/v1/matches`)

```json
{
  "ok": true,
  "provider": "XarrieR Sports",
  "version": "v1",
  "attribution": "https://www.xarriersports.com",
  "timestamp": "2026-12-18T20:00:00.000Z",
  "count": 1,
  "rateLimit": {
    "hourlyLimit": 60,
    "hourlyRemaining": 59,
    "dailyLimit": 250,
    "dailyRemaining": 249
  },
  "data": [
    {
      "id": "mk_4495548",
      "date": "2026-12-18",
      "startTime": "22:30",
      "status": "LIVE",
      "minute": "24'",
      "league": {
        "slug": "ger.1",
        "name": "Almanya Bundesliga",
        "country": "Almanya"
      },
      "home": { "name": "Bayern Münih", "shortName": "BAY", "score": 1 },
      "away": { "name": "Werder Bremen", "shortName": "WER", "score": 0 },
      "summary": {
        "xG": { "home": 2.48, "away": 0.84, "total": 3.32 },
        "probabilities": {
          "homeWinPct": 76.2,
          "drawPct": 14.8,
          "awayWinPct": 9.0,
          "over25Pct": 68.4,
          "bttsYesPct": 51.2
        }
      },
      "url": "https://www.xarriersports.com/?mac=mk_4495548"
    }
  ]
}
```

---

## Türkçe Özet

**XarrieR Sports Ücretsiz Futbol Veri API (v1)** ile 150+ ligden canlı skorları, günlük fikstürleri, resmi puan durumlarını ve özet gol beklentisi (`xG`) verilerini projelerinize saniyeler içinde entegre edebilirsiniz.

- **Ücretsiz Bağımsız API Anahtarı Al:** [https://www.xarriersports.com/api-merkezi](https://www.xarriersports.com/api-merkezi)
- **Ücretsiz Kota:** Saatlik **60 istek**, günlük **250 istek** (her kayıtlı üyeye özel).
- **Web Platformu:** [https://www.xarriersports.com](https://www.xarriersports.com)
