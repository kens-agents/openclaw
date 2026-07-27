# Git / GitHub Workflow

Agent→Ken code workflow and git conventions. For behavioral rules, see [MEMORY.md](../MEMORY.md); for environment setup, see [TOOLS.md](../TOOLS.md).

## Agent→Ken Code Workflow (CANONICAL)

1. **Source of truth:** Ken's `kendawson-online/<project>`. Agent's `kens-agents/<project>` is a **fork** — not independent.
2. **Start:** sync fork's `main` from Ken's repo (`gh repo sync`), branch off it (`feat/...` or `test/...`).
3. **Local work:** use `~/Agents/<project>/`. Self-inspect: dev server on :1337, browser console, verify diff.
4. **Commit + push:** commit to branch, push to `kens-agents/<project>`. **Never push to `kendawson-online`.**
5. **Open PR:** `gh pr create --repo kendawson-online/<project> --head kens-agents:<branch> --base main`. Include description + link Deck card.
6. **Notify Ken:** post PR comment **@mentioning** `@kendawson-online` (formal review request doesn't work — owner can't review own repo).
7. **Ken's deploy philosophy:** code lives in GitHub; website deployed FROM it. Exception: jesusprayer.net is git-auto-deploy (never FTP).
8. **Ken reviews + merges.** Agent never merges into `kendawson-online`.
9. **After merge:** sync fork's `main` from Ken's repo before next work.

## Pushing to `kens-agents` repos (email privacy)

GitHub rejects pushes if author/committer email isn't verified on the account. Fix: use noreply address `94186770+kens-agents@users.noreply.github.com`:

```bash
NOREPLY="94186770+kens-agents@users.noreply.github.com"
GIT_AUTHOR_NAME="Ken's Agents" GIT_AUTHOR_EMAIL="$NOREPLY" \
GIT_COMMITTER_NAME="Ken's Agents" GIT_COMMITTER_EMAIL="$NOREPLY" \
git commit --amend --no-edit
git push origin master
```

**Workspace git identity** is permanently set to noreply. Future pushes just work. The above is only needed for OTHER repos (e.g. `~/Agents/<project>` clones).

## npm audit fix Safety

- **`npm audit fix --force` can trigger SemVer-major upgrades that silently break builds** — the `--force` flag allows npm to upgrade across major version boundaries.
- Always check the output for "SemVer major" upgrade notices.
- Immediately run `npm run build` and `npm test` after any audit fix.
- Read the changelog/migration docs for any major-version packages that were upgraded.
- Example: `rollup-plugin-copy` 0.x → 2.0.1 changed the `targets` config API from `{ src, dest }` arrays to `{ from: to }` objects, silently breaking the build.

## File Deletion Safety

- **Before deleting any file, search ALL config files for aliases or references to it.** A file can be "unused" by source code but critical for build/test config.
- Run:
  ```bash
  grep -rn "path/to/file" *.config.js *.config.ts *.json .dockerignore .gitignore --exclude-dir=node_modules
  ```
- This catches aliases (vitest, webpack, rollup, tsconfig), Dockerfile COPY targets, and gitignore references.
- Example: deleted `src/mocks/swiper-mock.js` as "dead code", but `vitest.config.js` aliased `swiper` to that exact path — broke 5 test files.

---

*For behavioral rules (fork+PR discipline, never push to kendawson-online), see [MEMORY.md](../MEMORY.md).*
