# Laravel Boost MCP Server

Installed in `~/Agents/pmserve` via `composer require laravel/boost --dev`. Registered in `openclaw.json` as `laravel-boost` (stdio transport).

## Tools (9)

| Tool | Purpose |
|------|---------|
| `application-info` | App environment and config overview |
| `browser-logs` | Browser console errors |
| `database-connections` | Active DB connections |
| `database-query` | Read-only SQL queries; use instead of raw tinker |
| `database-schema` | Inspect table structure before writing migrations or models |
| `get-absolute-url` | Resolve relative URLs |
| `last-error` | Most recent application error |
| `read-log-entries` | Laravel log entries |
| `search-docs` | Version-specific Laravel/package docs; always use before code changes. Pass `packages` array to scope results |

## Usage

`php artisan boost:mcp` starts the server; OpenClaw gateway auto-manages it via `openclaw.json`.

## Two frontends, two stacks

- **`~/Agents/pmserve`** — Laravel backend dashboard/pages use **Vue + Inertia**. The Boost MCP, `inertia-vue-development` skill, and Laravel conventions all apply when working on this app.
- **`~/Agents/pushupman`** — Pushup Manager SPA uses **Preact**. Laravel/Vue skills and conventions do not apply to frontend design. The Boost MCP may still be useful for querying Laravel routes or searching API docs when debugging SPA↔API interaction, but not for building the SPA itself.

## Boost skills (6)

`fortify-development`, `inertia-vue-development`, `laravel-best-practices`, `pest-testing`, `tailwindcss-development`, `wayfinder-development`. All apply when working on pmserve; none apply when working on pushupman frontend.

## Project AGENTS.md

Boost installed a project-specific `~/Agents/pmserve/AGENTS.md` with Laravel conventions (Inertia/Vue, Fortify, Sanctum, Pest, Pint, Wayfinder, TailwindCSS). This is separate from the OpenClaw workspace `AGENTS.md`.
