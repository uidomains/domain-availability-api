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
