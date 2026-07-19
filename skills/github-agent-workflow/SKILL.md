---
name: github-agent-workflow
description: Execute the canonical Agent→Ken GitHub code workflow (fork from kendawson-online, branch, work in ~/Agents, open PR with @mention, Ken merges). Use when someone says "do a PR", "submit a change to GitHub", "push the code to Ken's repo", "open a pull request for <project>", "work on <project> and get it reviewed", or discusses agent GitHub workflow, fork+PR process, or contributing code to kendawson-online repos.
version: 1.0.0
metadata: {"clawdbot":{"emoji":"🔀","requires":{"bins":["gh","git"]}}}
---

# GitHub Agent→Ken Workflow

Direct the agent through the verified fork+PR code pipeline for Ken's repos.
Source of truth is `kendawson-online/<project>`; the agent works in a
`kens-agents/<project>` **fork** and never pushes to `kendawson-online` directly.
Proven end-to-end via the todo project (PR #1 merged 2026-07-18).

## Quick Reference

| User wants... | Do this |
|---------------|---------|
| Submit a code change | Fork+PR pipeline below (Steps 1–7) |
| "Push to Ken's repo" | Open a PR to `kendawson-online/<project>` — NEVER direct push |
| Work on an existing project | Clone into `~/Agents/<project>`, branch off synced fork `main` |
| Notify Ken of a PR | Post PR comment `@mention`ing `@kendawson-online` |
| Start a brand-new project | Confirm with Ken first; fork or create under `kens-agents` per his call |
| Something fails mid-PR | Fix in the branch, push to fork, PR updates automatically |

## Important Rules

1. **Never push to `kendawson-online` directly.** Even though `kens-agents` is a
   write collaborator on all 12 repos, fork+PR is the discipline. Direct push
   bypasses Ken's review and branch protection.
2. **The fork stays byte-identical to source.** Do NOT customize fork files
   (e.g. adding "Forked copy" notes to README). GitHub's "Forked from" label
   is sufficient. A customized fork breaks `gh pr create` (no fork graph).
3. **Notify via @mention, not review request.** Ken *owns* the target repo, so
   GitHub rejects owner-as-reviewer. A PR comment `@mention`ing
   `@kendawson-online` fires his mobile notification reliably.
4. **Use the workspace git identity.** Commits use the noreply address
   `94186770+kens-agents@users.noreply.github.com` (set globally in the
   workspace). "Keep my email private" stays ON — never expose the real email.
5. **Self-inspect before PR.** Run a dev server on **port 1337** (loopback),
   check the browser console, verify the diff. Confirm before starting any
   listener.

## Workflow (canonical — 7 steps)

1. **Source of truth:** Ken's `kendawson-online/<project>`. The
   `kens-agents/<project>` repo is a **fork** (set up once); not standalone.
2. **Sync:** pull the fork's `main` from Ken's repo (or `gh repo sync`),
   then branch off it (`feat/…`, `test/…`).
3. **Local work:** clone/use the repo under `~/Agents/<project>/`. Make changes,
   then self-inspect on `:1337`.
4. **Commit + push:** commit to the branch, push to `kens-agents/<project>`
   (**never** `kendawson-online`). Do NOT edit fork files to add attribution.
5. **Open PR** — example command (adjust repo/branch names as needed):
   `gh pr create --repo kendawson-online/<project> --head kens-agents:<branch> --base main`.
   Include a clear description + link the relevant Deck card.
6. **Notify Ken:** post a PR comment `@mention`ing `@kendawson-online`. (Optionally add Ken as a collaborator on the fork to enable formal review requests.)
7. **Ken reviews + merges.** Agent never merges into `kendawson-online`. Live
   deploy is Ken's call.

## Gotchas

- **Standalone repo ≠ fork.** If `gh pr create` says "No commits between…", the
  agent repo isn't a real fork — recreate it as a fork of `kendawson-online`.
- **Branch protection (public repos):** `kens-agents` write access cannot
  push/merge to `main` on the 7 public repos (protection + "do not allow
  bypassing" applies to admins too). Private repos have NO protection (Free
  plan) — fork+PR discipline is the only guardrail there.
- **`git commit --amend --reset-author --author=…` FAILS** ("options cannot be
  used together"). Use `GIT_AUTHOR_EMAIL` / `GIT_COMMITTER_EMAIL` env-vars
  instead when re-authoring.
- **jesusprayer.net is an exception:** git-auto-deploy only — never FTP/out-of-
  band push (would clobber the auto-deploy). All other sites: deploy is Ken's
  call after merge.

## Further Reading

- `MEMORY.md` (workspace) — canonical workflow section + branch-protection notes.
- Nextcloud Deck — per-project boards track the actual work; the Projects board
  is the index layer. Create a card for code work when Ken asks.
