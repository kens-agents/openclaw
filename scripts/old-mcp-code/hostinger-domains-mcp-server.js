// Read-only Hostinger Domains MCP server handler.
// Source: drafted with Kodee (Hostinger LLM), corrected 2026-07-17 per
// scripts/hostinger/NOTES.md (real API paths + Cloudflare User-Agent header).
// Transport: stdio (spawned as a subprocess by an MCP client).
// Auth: API token read from `pass` (hostinger-api-token) at startup — never
// hardcoded, never stored in openclaw.json. Token is full-access, but this
// handler only defines GET tools, so it is read-only by construction.

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { execFileSync } from "node:child_process";
import { z } from "zod";

function getSecret(name) {
  return execFileSync("pass", ["show", name], { encoding: "utf8" }).trim();
}

const API_TOKEN = getSecret("hostinger-api-token");

const API_BASE = "https://developers.hostinger.com";
// Hostinger's API sits behind Cloudflare, which 403s default script user-agents
// (Error 1010). A browser-like UA is required or the call is blocked pre-auth.
const UA =
  "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36";

const server = new McpServer({ name: "hostinger-domains", version: "1.0.0" });

async function hostingerApi(path) {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: {
      Authorization: `Bearer ${API_TOKEN}`,
      "Content-Type": "application/json",
      "User-Agent": UA,
    },
  });

  if (!res.ok) throw new Error(`Hostinger API error: ${res.status}`);
  return res.json();
}

// Dedup/label per Ken's canonical rule (scripts/hostinger/NOTES.md):
//   group_key = subscription_id || id || `${type}:${domain}:${expires_at||''}`
// Keep rows that share a domain name if they have DIFFERENT types (e.g.
// `domain` vs `email`); collapse only when they share the same resource key.
// We never drop a row here — we tag each with a resource_label and flag
// domain_shared so consumers can tell the duplicate-domain rows apart.
const TYPE_LABELS = { domain: "Domain registration", email: "Email service" };

function groupKey(row) {
  if (row.subscription_id != null) return `sub:${row.subscription_id}`;
  if (row.id != null) return `id:${row.id}`;
  return `${row.type}:${row.domain}:${row.expires_at || ""}`;
}

// Build a map of domain -> website info from the hosting websites list, so
// list_domains can flag which domains actually have a hosted site.
async function getWebsitesByDomain() {
  const res = await hostingerApi("/api/hosting/v1/websites");
  const list = Array.isArray(res?.data) ? res.data : (Array.isArray(res) ? res : []);
  const map = new Map();
  for (const w of list) {
    if (w.domain) map.set(w.domain, w);
  }
  return map;
}

function enrichPortfolio(rows, websitesByDomain) {
  const safe = Array.isArray(rows) ? rows : [];
  const domainCounts = new Map();
  for (const r of safe) {
    const d = r.domain ?? "";
    domainCounts.set(d, (domainCounts.get(d) || 0) + 1);
  }
  return safe.map((r) => {
    const site = websitesByDomain.get(r.domain);
    return {
      ...r,
      resource_label: TYPE_LABELS[r.type] ?? r.type ?? null,
      group_key: groupKey(r),
      domain_shared: (domainCounts.get(r.domain ?? "") || 0) > 1,
      has_website: Boolean(site),
      website_enabled: site ? site.is_enabled ?? null : null,
      website_vhost_type: site ? site.vhost_type ?? null : null,
    };
  });
}

server.tool(
  "list_domains",
  {
    status: z.enum(["all", "active", "expired", "pending", "cancelled"]).default("all").describe("Filter by domain status"),
    search: z.string().optional().describe("Free-text search term"),
    limit: z.number().default(50).describe("Maximum rows to return"),
    cursor: z.string().optional().describe("Pagination cursor from a previous call"),
  },
  async ({ status = "all", search, limit = 50, cursor }) => {
    const qs = new URLSearchParams();
    if (status) qs.set("status", status);
    if (search) qs.set("search", search);
    qs.set("limit", String(limit));
    if (cursor) qs.set("cursor", cursor);

    const data = await hostingerApi(`/api/domains/v1/portfolio?${qs.toString()}`);
    const websitesByDomain = await getWebsitesByDomain();
    const enriched = enrichPortfolio(data, websitesByDomain);

    return {
      content: [{ type: "text", text: JSON.stringify(enriched, null, 2) }],
    };
  }
);

server.tool(
  "list_websites",
  {
    username: z.string().optional().describe("Filter websites by hosting username"),
  },
  async ({ username } = {}) => {
    const res = await hostingerApi("/api/hosting/v1/websites");
    let list = Array.isArray(res?.data) ? res.data : (Array.isArray(res) ? res : []);
    if (username) list = list.filter((w) => w.username === username);
    return {
      content: [{ type: "text", text: JSON.stringify(list, null, 2) }],
    };
  }
);

server.tool(
  "get_domain_details",
  {
    domain: z.string().describe("The domain name, e.g. example.com"),
  },
  async ({ domain }) => {
    const data = await hostingerApi(`/api/domains/v1/portfolio/${encodeURIComponent(domain)}`);
    return {
      content: [{ type: "text", text: JSON.stringify(data, null, 2) }],
    };
  }
);

await server.connect(new StdioServerTransport());
