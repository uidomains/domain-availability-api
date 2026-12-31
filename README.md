# Domain availability API: examples in cURL, Python and Node.js

Check whether domain names are registered from your own code with the [UI Domains API](https://www.uidomains.com/domain-api). JSON over HTTPS, with a free key.

- **Free key:** 500 availability requests a day, up to 25 names in each.
- **Extensions:** .com, .net, .org, .app, .dev and many more. Some country extensions, such as .io, are not covered yet. One uncovered name makes the API refuse the whole request with `unsupported_tld`, so leave those out.
- **More than availability:** lookalike domains, reverse nameserver lookup, archive history and extension statistics also work with a free key.

## Quick start

1. [Get a free API key](https://www.uidomains.com/domain-api).
2. Put it in your environment. Keep it on your server, never in browser code.

```sh
export UIDOMAINS_API_KEY="your-key"
```

3. Check some names:

```sh
curl --request POST "https://www.uidomains.com/api/v1/domains/availability" \
  --header "Authorization: Bearer $UIDOMAINS_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{"domains":["example.com","nextgreatname.com"]}'
```

Response, shortened:

```json
{
  "data": [
    { "domain": "example.com", "available": false }
  ],
  "meta": { "count": 1, "plan": "free" }
}
```

## Examples

| File | What it does |
|---|---|
| [`examples/check.py`](examples/check.py) | Check any number of names from the command line or a file, 25 at a time. Python 3, no packages to install. |
| [`examples/check.mjs`](examples/check.mjs) | The same in Node.js 18 or newer, no packages to install. |
| [`examples/lookalikes.py`](examples/lookalikes.py) | List registered domains that look like yours, newest first. |

```sh
python3 examples/check.py example.com nextgreatname.com
python3 examples/check.py --file names.txt
node examples/check.mjs example.com nextgreatname.com
python3 examples/lookalikes.py yourbrand.com
```

## Endpoints that work with a free key

All paths start with `https://www.uidomains.com/api/v1`.

| Request | Returns |
|---|---|
| `POST /domains/availability` | Whether each name is registered |
| `GET /domains/{domain}/lookalikes` | Registered typos and added-word versions of a name |
| `GET /domains/{domain}/history` | What the site was used for, from archived pages |
| `GET /nameservers/{host}` | .com domains using a nameserver |
| `GET /keywords/{word}/extensions` | How often a word is used across extensions |
| `GET /tlds` and `GET /tlds/{tld}` | Registered, new and dropped counts by extension |
| `GET /drop-watch` | .com names expected to drop soon |

Paid plans add valuations, traffic estimates, name generation, dropped-domain data and higher limits. The [API page](https://www.uidomains.com/domain-api) has every endpoint and a request builder.

## What the other endpoints return

Real responses, shortened.

<details>
<summary><b>Lookalike domains</b>: typos and added words that are already registered</summary>

```sh
curl -s "https://www.uidomains.com/api/v1/domains/yourbrand.com/lookalikes" \
  -H "Authorization: Bearer $UIDOMAINS_API_KEY"
```

```json
{
  "data": {
    "domain": "yourbrand.com",
    "checked": 225,
    "registered": [
      { "domain": "yourbrand-app.com", "type": "word", "firstSeen": "2026-11-28", "recent": false }
    ]
  }
}
```

The names in this one are placeholders.
</details>

<details>
<summary><b>Archive history</b>: what a site was used for</summary>

```sh
curl -s "https://www.uidomains.com/api/v1/domains/coffee.com/history" \
  -H "Authorization: Bearer $UIDOMAINS_API_KEY"
```

```json
{
  "data": {
    "domain": "coffee.com",
    "archived": true,
    "use": "redirect",
    "label": "Redirected to peets.com (2026)",
    "firstYear": 1998,
    "lastYear": 2026
  }
}
```
</details>

<details>
<summary><b>Reverse nameserver lookup</b>: .com domains on a nameserver</summary>

```sh
curl -s "https://www.uidomains.com/api/v1/nameservers/ns1.bodis.com?limit=1000&offset=0" \
  -H "Authorization: Bearer $UIDOMAINS_API_KEY"
```

```json
{
  "data": { "kind": "host", "nameserver": "ns1.bodis.com", "category": "parking", "domains": ["..."] },
  "meta": { "total": 30025, "count": 1000, "limit": 1000, "offset": 0, "nextOffset": 1000 }
}
```

Keep asking with `offset` set to `nextOffset` until it is `null`.
</details>

<details>
<summary><b>Extension statistics</b>: size and growth</summary>

```sh
curl -s "https://www.uidomains.com/api/v1/tlds/xyz" \
  -H "Authorization: Bearer $UIDOMAINS_API_KEY"
```

```json
{
  "data": {
    "tld": "xyz",
    "domains": 12868049,
    "asOf": "2026-12-31",
    "newPerDay": 52324,
    "droppedPerDay": 20112,
    "days": [ { "day": "2026-12-31", "domains": 12868049, "added": 42947, "dropped": 56561 } ]
  }
}
```

Daily files for every extension are in [domain-registration-statistics](https://github.com/uidomains/domain-registration-statistics).
</details>

## Ideas for what to build

- **A name shortlist tool:** combine your own word lists, check them in batches and keep what is open.
- **A brand monitor:** run `lookalikes.py` every week and compare it with last week's list.
- **A sign-up form helper:** tell people whether the domain they typed is registered. Call the API from your server so the key stays private.
- **A drop alert:** read `/drop-watch` each morning and message yourself the names that fit your rules.

## Limits and good habits

- Send names in batches of 25 rather than one at a time. Each batch counts as one request.
- Every response has `X-RateLimit-Limit`, `X-RateLimit-Remaining` and `X-RateLimit-Reset`. Slow down when the remaining count gets low.
- Save results you will need again. The cache changes once a night, so checking the same name every minute tells you nothing new.

## Errors

Errors come back as `{ "error": { "code": "...", "message": "..." } }`.

| Status | Meaning |
|---|---|
| 400 | Something in the request is wrong, such as an extension that is not covered |
| 401 | The key is missing or not active |
| 402 | The endpoint needs a paid plan |
| 429 | Limit reached. `X-RateLimit-Reset` gives the time it resets, in Unix seconds |
| 503 | Temporarily unavailable. Try again shortly |

## Good to know

Results come mostly from a cache updated nightly, so a name registered today can still show as available. Confirm at the registrar before you buy.

Want this inside an AI assistant instead? See the [MCP server](https://github.com/uidomains/domain-mcp-server).

The example code is MIT licensed. Use of the API is covered by the [UI Domains terms](https://www.uidomains.com/terms-and-conditions).
