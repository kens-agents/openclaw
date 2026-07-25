# Hostinger Domains MCP server

A **read-only** MCP (Model Context Protocol) server that exposes Ken's Hostinger
domain portfolio and hosted websites to OpenClaw as three tools: `list_domains`,
`list_websites`, and `get_domain_details`.

- **Transport:** stdio (OpenClaw spawns it as a subprocess).
- **Registered in OpenClaw as:** `hostinger` (via `openclaw mcp add`).
- **Read-only by construction:** the handler only defines GET tools, so even
  though the API token is full-access, the server cannot write to Hostinger.

## Files

- `hostinger-domains-mcp-server.js` — the server (ESM, Node). Spawns via stdio,
  defines the two tools, reads the token from `pass` at startup.
- `package.json` — `"type": "module"`; deps: `@modelcontextprotocol/sdk`, `zod`.
- `package-lock.json` — lockfile from `npm install`.
- `hostinger-openapi-1.8.0.json` — the **official Hostinger API documentation** (OpenAPI
  1.8.0 spec). This is the source of truth for all endpoints and field names used
  here (domain portfolio, website hosting). Copied from Hostinger's developer
  docs; consult it when adding or changing tools.
  the source of truth for endpoints/fields).
- `list_domains.schema.json`, `get_domain_details.schema.json` — original draft
  schemas (historical; the live code now uses Zod schemas inline, not these).
- `node_modules/` — installed deps. **Excluded from USB backup** (see below).

## API

- **API documentation:** `hostinger-openapi-1.8.0.json` in this folder — the
  official Hostinger OpenAPI 1.8.0 spec. All endpoints/fields below come from it.
- **Base URL:** `https://developers.hostinger.com`
- **Auth:** HTTP Bearer token, read at startup from `pass` entry
  `hostinger-api-token` via `execFileSync("pass", ["show", ...])`. The token is
  **never** written to `openclaw.json` or any `--env`.
- **Endpoints used:**
  - `GET /api/domains/v1/portfolio` — domain list → `list_domains`
  - `GET /api/domains/v1/portfolio/{domain}` — domain details → `get_domain_details`
  - `GET /api/hosting/v1/websites` — hosted websites list → `list_websites`
    (classic hosting; Horizons endpoint `/api/horizons/v1/websites` exists but is
    not used).
  - (available but not exposed) `GET /api/domains/v1/portfolio/{domain}/renewal`

## ⚠️ Cloudflare User-Agent requirement

Hostinger's API sits behind Cloudflare, which rejects default script
user-agents with **HTTP 403, Error 1010** before the token is even checked.
The handler sends a browser-like `User-Agent` header on every `fetch`, which is
required for the calls to succeed.

## Tool inputs (Zod schemas)

`list_domains`:
- `status`: enum `all|active|expired|pending|cancelled` (default `all`)
- `search`: string (optional, free-text)
- `limit`: number (default 50)
- `cursor`: string (optional, pagination)

`get_domain_details`:
- `domain`: string (required)

- `list_websites`:
  - `username`: string (optional, filter by hosting username)
  - Returns the hosting websites list (`GET /api/hosting/v1/websites`, which
    returns `{ data: [...], meta }`; the `data` array is returned).
  - Each row: `domain`, `vhost_type`, `is_enabled`, `username`, `client_id`,
    `order_id`, `created_at`, `root_directory`, `parent_domain`.

## Dedup / labeling (in `list_domains`)

The portfolio list can return the **same `domain` string more than once** because
it's a label shared by different resource kinds (e.g. the domain registration vs
an email service tied to that domain). The handler tags each row instead of
dropping anything:

- `group_key` = `subscription_id` → `id` → `` `${type}:${domain}:${expires_at||''}` ``
  (live rows have `id`, so `group_key = id:<n>`).
- `resource_label`: `domain` → "Domain registration", `email` → "Email service",
  else the raw `type` (e.g. `free_domain`).
- `domain_shared`: `true` when the same `domain` appears more than once.

Rows are **never collapsed** — only labeled — so the duplicate `kendawson.cloud`
rows (a `free_domain` with no expiry and a `Domain registration` expiring
2027-05-25) stay distinguishable. Dedupe by `(resource_type, unique_id)`, not by
domain string alone.

### `has_website` join
`list_domains` also fetches the hosting websites list and joins it on `domain`,
adding to each domain row:
- `has_website`: true if a hosted site exists for that domain
- `website_enabled`: the site's `is_enabled` (or null)
- `website_vhost_type`: the site's `vhost_type` (or null)

This is the cross-check between the domain portfolio and the actual hosted
footprint (e.g. which domains have a live site, subdomains like
`catalogue.em3k.org`, or the main `kendawson.online` vhost).

## How it's wired into OpenClaw

Registered with:

```bash
openclaw mcp add hostinger \
  --command node \
  --arg /home/ken/.openclaw/workspace/scripts/hostinger/hostinger-domains-mcp-server.js \
  --transport stdio
```

`openclaw mcp add` probes the server before saving. Status checks:
`openclaw mcp list` (shows `hostinger`), `openclaw mcp doctor` (→ `ok`),
`openclaw mcp probe` (→ `3 tools`).

**To remove:** `openclaw mcp unset hostinger`

## Backup notes

`node_modules/` here is excluded from the USB backup: `backup-manifest.json`
lists `"exclude": ["node_modules", "scripts/hostinger/node_modules"]` and
`openclaw_backup.py` passes those as `--exclude` to tar. (`node_modules` is also
already gitignored from the GitHub backup.)

## Official Hostinger API MCP server (alternative — not used)

Hostinger publishes an official MCP server: **https://github.com/hostinger/api-mcp-server**
(`npm install -g hostinger-api-mcp`). It ships scoped binaries including
`hostinger-domains-mcp` (19 domain tools), `hostinger-hosting-mcp` (48 tools:
cache, databases, cron, websites), `hostinger-dns-mcp` (8), `hostinger-vps-mcp`
(62), and more — covering the breadth this small server does not (DNS zones,
WHOIS, domain availability, etc.).

**Decision:** this custom server stays as the minimal read-only view with the
`has_website` join and `domain_shared` labeling. If broader coverage is ever
needed, adopt the official `hostinger-domains-mcp` / `hostinger-hosting-mcp`
rather than expanding this one. Token discipline (no token in `openclaw.json`)
still applies if the official server is adopted.
