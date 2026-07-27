# Skill Modifications

This file tracks local modifications to installed third-party skills. If a skill is updated/reinstalled from ClawHub, these patches may need to be re-applied.

---

## openclaw-nextcloud (v0.3.0)

**Modified:** 2026-07-27
**Reason:** Nextcloud 34.0.2 returns 403 Forbidden on Deck DELETE operations when the request lacks `Content-Type: application/json`. The original skill uses `this._headers` (OCS-APIRequest + Accept only) for all Deck DELETE calls. Changing to `this._jsonHeaders` (adds Content-Type: application/json) resolves the 403.

**Likely cause:** Nextcloud version difference. The skill author may be running an older Nextcloud version where DELETE without Content-Type works. Nextcloud 34.0.2 appears to require it.

**File:** `scripts/nextcloud.js`

**Patch (4 lines changed):**

```
--- original
+++ patched
@@ deleteBoard @@
-await request(`${this._base}/boards/${boardId}`, { method: "DELETE", headers: this._headers });
+await request(`${this._base}/boards/${boardId}`, { method: "DELETE", headers: this._jsonHeaders });

@@ deleteStack @@
-await request(`${this._base}/boards/${boardId}/stacks/${stackId}`, { method: "DELETE", headers: this._headers });
+await request(`${this._base}/boards/${boardId}/stacks/${stackId}`, { method: "DELETE", headers: this._jsonHeaders });

@@ deleteCard @@
-await request(`${this._base}/boards/${boardId}/stacks/${stackId}/cards/${cardId}`, { method: "DELETE", headers: this._headers });
+await request(`${this._base}/boards/${boardId}/stacks/${stackId}/cards/${cardId}`, { method: "DELETE", headers: this._jsonHeaders });

@@ deleteLabel @@
-await request(`${this._base}/boards/${boardId}/labels/${labelId}`, { method: "DELETE", headers: this._headers });
+await request(`${this._base}/boards/${boardId}/labels/${labelId}`, { method: "DELETE", headers: this._jsonHeaders });
```

**Re-apply instructions:** After reinstalling/updating the skill from ClawHub, search `nextcloud.js` for all Deck DELETE lines using `this._headers` and replace with `this._jsonHeaders`. There are exactly 4 occurrences: deleteBoard, deleteStack, deleteCard, deleteLabel.

**Verification:** After re-applying, test with:
```bash
node scripts/nextcloud.js cards delete --board <id> --stack <id> --card <id>
```
A successful deletion returns `{ "success": true, "id": "<cardId>" }`. A 403 means the patch needs re-applying.
