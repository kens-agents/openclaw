# Dev Workspace & Testing

Local coding environment setup and browser testing conventions.

## Workspace

- **Root:** `/home/ken/Agents/` — local coding projects. NOT a git repo itself. Lives OUTSIDE `~/.openclaw/workspace`.
- **Structure:** each project is its own subfolder (`~/Agents/<project>/`).
- **Package manager:** Ken uses **npm** (not npx/pnpm). Prefer `npm` commands.
- **Version control:** when ready to ship, `git init` inside subfolder, push to `kens-agents/<project>` on GitHub. NEVER push to `kendawson-online` or the 4 orgs.
- **⚠️ Remote guard:** clones of Ken's repos have `origin` pointing at `kendawson-online`. NEVER push to that origin — always push to a `kens-agents` remote. Confirm target before pushing.

## Dev Server — port 1337 only

Nextcloud on port 80 — never bind to 80. Use **port 1337**.

### Browser automation testing (preferred)

**Apache2 test vhost** at `/var/www/html` (port 1337): production-like MIME types, CORS headers, proper HTTP response handling. Also **port-forwarded in the router** — accessible from other devices on the network by IP address. Python/PHP dev servers don't support this.

- Source of truth is always `~/Agents/<project>/`. Copy/rsync project files to `/var/www/html/` for serving — never edit or work directly from that directory.
- **Cleanup rule:** after testing is done and code is checked in, remove all project files from `/var/www/html/`. Leave only `apache.default.index.html.bak` (the default Apache landing page backup). If unsure which files are project files vs system files, **ask before deleting**.
- Anything in `/var/www/html/` is **temporary testing data** — treat it as disposable. Never rely on it as a code store.
- Hands-off: `/var/www/nextcloud` and `/var/www/cc` (port 2112).
- Ports 80/443/8080/2112 occupied — ALWAYS use `:1337`.
- **Browser SSRF policy:** loopback URLs allowed via `browser.ssrfPolicy.allowedHostnames`. Loopback-only.

### Quick CLI-only checks (fallback)

- `python3 -m http.server 1337` — minimal server, no MIME/CORS. Run from `~/Agents/<project>/` for one-off `curl`/`wget` checks.
- `php -S localhost:1337` — for PHP projects only.
- Run in background, stop when done. Confirm before starting any listener.
- **Never use Python/PHP servers for browser automation** — they lack MIME types and CORS headers, causing false failures.

## Browser (managed Chromium)

- **Open a local page:** `browser start` FIRST, then `open` with `profile="openclaw"`, then `act`/`snapshot`.
- **Do NOT** use `browser open` as first step — fails without running Chrome.
- **Dev server:** launch with exec `background: true`. Inline `nohup ... &` gets SIGTERM'd before it binds.
- **Verify hover/focus CSS:** read matched stylesheet rule (`document.styleSheets[...].cssRules`), NOT `getComputedStyle().opacity` — automation cursor leaves element hovered.
