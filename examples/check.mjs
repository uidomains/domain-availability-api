// Check domain names with the UI Domains API. Node.js 18 or newer.
//   export UIDOMAINS_API_KEY="your-key"
//   node check.mjs example.com nextgreatname.com
const names = process.argv.slice(2);
const key = process.env.UIDOMAINS_API_KEY;
const BATCH = 25; // names per request on a free key

if (!key || !names.length) {
  console.error('Usage: UIDOMAINS_API_KEY=your-key node check.mjs name.com another.com');
  process.exit(1);
}

for (let i = 0; i < names.length; i += BATCH) {
  const response = await fetch('https://www.uidomains.com/api/v1/domains/availability', {
    method: 'POST',
    headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ domains: names.slice(i, i + BATCH) }),
  });
  if (!response.ok) {
    console.error(`${response.status}: ${(await response.text()).slice(0, 500)}`);
    process.exit(1);
  }
  const { data } = await response.json();
  for (const row of data) {
    const status = row.error ? `not checked (${row.error})` : row.available ? 'available' : 'registered';
    console.log(`${row.domain}\t${status}`);
  }
}
