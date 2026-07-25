#!/usr/bin/env python3
"""Quick test to verify Hostinger Mail API connectivity and get the mailbox resource ID."""

import os
import subprocess
import sys

# Read token from pass
token = subprocess.run(
    ["pass", "show", "hostinger-api-token-email"],
    capture_output=True, text=True
).stdout.strip()

if not token:
    print("ERROR: hostinger-api-token-email not found in pass", file=sys.stderr)
    sys.exit(1)

import hostinger_mail_api
from hostinger_mail_api.rest import ApiException

configuration = hostinger_mail_api.Configuration(access_token=token)

with hostinger_mail_api.ApiClient(configuration) as api_client:
    # Step 1: Get authenticated account info
    account_api = hostinger_mail_api.AccountApi(api_client)
    try:
        me = account_api.get_current_account()
        print("=== Account Info ===")
        # Inspect actual fields
        print(f"  Response type: {type(me.data)}")
        print(f"  Available fields: {list(me.data.__dict__.keys())}")
        print(f"  Mailboxes:")
        for mb in me.data.mailboxes:
            print(f"    Fields: {list(mb.__dict__.keys())}")
            print(f"    - {mb}")
    except ApiException as e:
        print(f"ERROR: AccountApi failed: {e}", file=sys.stderr)
        sys.exit(1)

    # Step 2: List folders for the first mailbox
    if me.data.mailboxes:
        mailbox_id = me.data.mailboxes[0].resource_id
        folders_api = hostinger_mail_api.FoldersApi(api_client)
        try:
            folders = folders_api.list_folders(mailbox_id)
            print("\n=== Folders ===")
            for f in folders.data:
                print(f"  Fields: {list(f.__dict__.keys())}")
                print(f"  - {f}")
        except ApiException as e:
            print(f"ERROR: FoldersApi failed: {e}", file=sys.stderr)

        # Step 3: List recent messages in INBOX
        messages_api = hostinger_mail_api.MessagesApi(api_client)
        try:
            messages = messages_api.list_messages(mailbox_id, "INBOX", per_page=5)
            print("\n=== Recent INBOX Messages ===")
            for m in messages.data:
                print(f"  Fields: {list(m.__dict__.keys())}")
                print(f"  UID {m.uid}: {m.subject} from {m.from_} date {m.date}")
        except ApiException as e:
            print(f"ERROR: MessagesApi failed: {e}", file=sys.stderr)

print("\n✅ API connection verified!")
