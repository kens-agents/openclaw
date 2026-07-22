## Incorrect Use of Description Flag in Nextcloud Deck

- **Date:** 2026-07-21
- **Description:** Attempted to update a card's description using `--description-file` instead of `--description`. This led to a failed update.
- **Corrected Command:**
  ```bash
  node scripts/nextcloud.js cards edit --board 3 --stack 9 --card 13 --description "Updated description"
  ```
