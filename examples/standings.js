/**
 * XarrieR Sports Football Data API (v1) — Node.js / Fetch Standings Example
 * Get your free independent API key at: https://www.xarriersports.com/api-merkezi
 *
 * Usage:
 *   XARRIER_API_KEY="xrs_live_your_key_here" node examples/standings.js tur.1
 */

const apiKey = (process.env.XARRIER_API_KEY || '').trim();
const league = process.argv[2] || 'tur.1';

if (!apiKey) {
  console.error('Set XARRIER_API_KEY first. Get a free key at https://www.xarriersports.com/api-merkezi');
  process.exit(1);
}

async function run() {
  const url = `https://www.xarriersports.com/api/v1/standings?league=${encodeURIComponent(league)}`;
  const res = await fetch(url, {
    headers: { 'X-API-Key': apiKey },
  });
  const payload = await res.json();
  if (!res.ok || !payload.ok) {
    console.error('API Error:', payload);
    process.exit(1);
  }

  console.log(`XarrieR Sports Standings — ${league}`);
  console.table(
    payload.data.slice(0, 10).map((r) => ({
      '#': r.rank,
      Team: r.team,
      P: r.played,
      W: r.won,
      D: r.drawn,
      L: r.lost,
      GD: r.goalDiff,
      PTS: r.points,
    }))
  );
  console.log('Rate Limit:', payload.rateLimit);
}

run().catch((err) => {
  console.error(err);
  process.exit(1);
});
