## Correct Syntax for Updating Nextcloud Deck Cards

- **Date:** 2026-07-21
- **Description:** When updating a card's description in Nextcloud Deck, use the `--description` flag with the description text provided inline. Do not use `--description-file`.
- **Command Example:**
  ```bash
  node scripts/nextcloud.js cards edit --board 3 --stack 9 --card 13 --description "Updated description"
  ```
