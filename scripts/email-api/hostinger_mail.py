#!/usr/bin/env python3
"""
hostinger_mail.py — CLI wrapper for Hostinger Mail API (Agentic Mail).

Provides subcommands for account info, folders, messages (list/read/send/
delete/move/search), and webhooks. Designed to be called from shell by
OpenClaw agent (same pattern as scripts/nextcloud.js).

Authentication: bearer token read from `pass show hostinger-api-token-email`.

Usage:
  python3 hostinger_mail.py account
  python3 hostinger_mail.py folders list
  python3 hostinger_mail.py messages list --folder INBOX
  python3 hostinger_mail.py messages read --folder INBOX --uid 42
  python3 hostinger_mail.py messages send --to user@example.com --subject "Hi" --body "Hello"
  python3 hostinger_mail.py messages delete --folder INBOX --uid 42
  python3 hostinger_mail.py messages move --folder INBOX --uid 42 --target INBOX.Trash
  python3 hostinger_mail.py messages search --folder INBOX --from alice@example.com
  python3 hostinger_mail.py webhooks list
"""

import argparse
import json
import os
import subprocess
import sys

# Use the venv's site-packages
VENV_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".venv")
if os.path.isdir(VENV_DIR):
    site_pkg = os.path.join(VENV_DIR, "lib",
                            f"python{sys.version_info.major}.{sys.version_info.minor}",
                            "site-packages")
    if os.path.isdir(site_pkg):
        sys.path.insert(0, site_pkg)

import hostinger_mail_api
from hostinger_mail_api.rest import ApiException

PASS_TOKEN_ENTRY = "hostinger-api-token-email"
MAILBOX_RESOURCE_ID = "AC4ff97111c6451fcbe67f2be5d228"


def get_token():
    """Read API token from pass."""
    result = subprocess.run(
        ["pass", "show", PASS_TOKEN_ENTRY],
        capture_output=True, text=True
    )
    token = result.stdout.strip()
    if not token:
        print(f"ERROR: could not read {PASS_TOKEN_ENTRY} from pass", file=sys.stderr)
        sys.exit(1)
    return token


def get_api_client():
    """Return an configured ApiClient."""
    token = get_token()
    configuration = hostinger_mail_api.Configuration(access_token=token)
    return hostinger_mail_api.ApiClient(configuration)


def cmd_account(args):
    """Get authenticated account info."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.AccountApi(api_client)
        try:
            me = api.get_current_account()
            out = {
                "order_resource_id": me.data.order_resource_id,
                "mailboxes": [
                    {"resource_id": mb.resource_id, "address": mb.address}
                    for mb in me.data.mailboxes
                ]
            }
            print(json.dumps({"data": out}, indent=2))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_folders_list(args):
    """List folders in the mailbox."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.FoldersApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        try:
            folders = api.list_folders(mailbox_id, page=args.page, per_page=args.per_page)
            out = [
                {
                    "path": f.path,
                    "name": f.name,
                    "message_count": f.message_count,
                    "unread_count": f.unread_count,
                    "special_use": f.special_use,
                }
                for f in folders.data
            ]
            pag = folders.pagination if hasattr(folders, "pagination") else None
            result = {"data": out}
            if pag:
                result["pagination"] = {
                    "page": pag.page, "per_page": pag.per_page,
                    "total": pag.total, "total_pages": pag.total_pages
                }
            print(json.dumps(result, indent=2))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_messages_list(args):
    """List messages in a folder."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.MessagesApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        try:
            messages = api.list_messages(
                mailbox_id, args.folder,
                page=args.page, per_page=args.per_page, sort=args.sort
            )
            out = [
                {
                    "uid": m.uid,
                    "subject": m.subject,
                    "from": m.from_,
                    "to": m.to,
                    "date": m.date,
                    "flags": m.flags,
                    "size": m.size,
                    "has_attachments": m.has_attachments,
                }
                for m in messages.data
            ]
            result = {"data": out}
            pag = messages.pagination if hasattr(messages, "pagination") else None
            if pag:
                result["pagination"] = {
                    "page": pag.page, "per_page": pag.per_page,
                    "total": pag.total, "total_pages": pag.total_pages
                }
            print(json.dumps(result, indent=2))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_messages_read(args):
    """Read a message (text content)."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.MessagesApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        try:
            text = api.get_message_text(mailbox_id, args.folder, args.uid)
            out = {
                "plain": text.data.plain if text.data.plain else "",
                "html": text.data.html if text.data.html else "",
            }
            print(json.dumps({"data": out}, indent=2))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_messages_get(args):
    """Get full message metadata."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.MessagesApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        try:
            msg = api.get_message(mailbox_id, args.folder, args.uid)
            print(json.dumps({"data": msg.data.to_dict()}, indent=2))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_messages_send(args):
    """Send an email message."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.MessagesApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        body_content = args.body
        # If --body-file is specified, read from file
        if args.body_file:
            with open(args.body_file, "r") as f:
                body_content = f.read()

        send_req = hostinger_mail_api.V1SendRequest(
            to=args.to,
            subject=args.subject,
            body=body_content,
            cc=args.cc if args.cc else None,
            bcc=args.bcc if args.bcc else None,
            in_reply_to=args.in_reply_to if args.in_reply_to else None,
            html=args.html,
        )
        try:
            api.send_email(mailbox_id, v1_send_request=send_req)
            print(json.dumps({"data": {"status": "sent", "to": args.to, "subject": args.subject}}))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_messages_delete(args):
    """Delete messages by UID(s)."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.MessagesApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        try:
            if len(args.uid) == 1:
                api.delete_message(mailbox_id, args.folder, args.uid[0])
            else:
                # Bulk delete
                bulk_req = hostinger_mail_api.V1FolderMessagesDeleteBulkRequest(
                    uids=args.uid
                )
                api.delete_messages(mailbox_id, args.folder,
                                    v1_folder_messages_delete_bulk_request=bulk_req)
            print(json.dumps({"data": {"status": "deleted", "uids": args.uid, "folder": args.folder}}))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_messages_move(args):
    """Move messages to a target folder."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.MessagesApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        try:
            if len(args.uid) == 1:
                move_req = hostinger_mail_api.V1FolderMessagesMoveRequest(
                    target_folder=args.target
                )
                api.move_message(mailbox_id, args.folder, args.uid[0],
                                 v1_folder_messages_move_request=move_req)
            else:
                bulk_req = hostinger_mail_api.V1FolderMessagesMoveBulkRequest(
                    uids=args.uid, target_folder=args.target
                )
                api.move_messages(mailbox_id, args.folder,
                                  v1_folder_messages_move_bulk_request=bulk_req)
            print(json.dumps({"data": {"status": "moved", "uids": args.uid,
                                       "from": args.folder, "to": args.target}}))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_messages_search(args):
    """Search messages in a folder."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.MessagesApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        # Build search request from optional filters
        filters = {}
        if args.from_:
            filters["from"] = args.from_
        if args.to:
            filters["to"] = args.to
        if args.subject:
            filters["subject"] = args.subject
        if args.body:
            filters["body"] = args.body
        if args.flags:
            filters["flags"] = args.flags
        if args.before:
            filters["before"] = args.before
        if args.after:
            filters["after"] = args.after
        if args.uid_min:
            filters["uid_min"] = args.uid_min
        if args.uid_max:
            filters["uid_max"] = args.uid_max
        if args.size_min:
            filters["size_min"] = args.size_min
        if args.size_max:
            filters["size_max"] = args.size_max

        search_req = hostinger_mail_api.V1FolderMessagesSearchRequest(**filters) if filters else None
        try:
            messages = api.search_messages(
                mailbox_id, args.folder,
                v1_folder_messages_search_request=search_req,
                page=args.page, per_page=args.per_page, sort=args.sort
            )
            out = [
                {
                    "uid": m.uid,
                    "subject": m.subject,
                    "from": m.from_,
                    "to": m.to,
                    "date": m.date,
                    "flags": m.flags,
                    "size": m.size,
                    "has_attachments": m.has_attachments,
                }
                for m in messages.data
            ]
            result = {"data": out}
            pag = messages.pagination if hasattr(messages, "pagination") else None
            if pag:
                result["pagination"] = {
                    "page": pag.page, "per_page": pag.per_page,
                    "total": pag.total, "total_pages": pag.total_pages
                }
            print(json.dumps(result, indent=2))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_messages_flags(args):
    """Update message flags (add/remove seen, flagged, etc.)."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.MessagesApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        try:
            flags_req = hostinger_mail_api.V1FolderMessagesFlagsBulkRequest(
                uids=args.uid,
                add=args.add_flags if args.add_flags else [],
                remove=args.remove_flags if args.remove_flags else [],
            )
            result = api.update_message_flags(mailbox_id, args.folder,
                                               v1_folder_messages_flags_bulk_request=flags_req)
            out = {
                "status": "updated",
                "uids": args.uid,
                "add": args.add_flags or [],
                "remove": args.remove_flags or [],
            }
            if hasattr(result, "data") and result.data:
                out["failed"] = [
                    {"uid": f.uid, "error": f.error}
                    for f in result.data.failed if hasattr(result.data, "failed")
                ] if hasattr(result.data, "failed") else []
            print(json.dumps({"data": out}))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def cmd_webhooks_list(args):
    """List webhooks for the mailbox."""
    with get_api_client() as api_client:
        api = hostinger_mail_api.WebhooksApi(api_client)
        mailbox_id = args.mailbox_id or MAILBOX_RESOURCE_ID
        try:
            hooks = api.list_webhooks(mailbox_id)
            out = [
                {
                    "id": h.id if hasattr(h, "id") else h.webhook_id,
                    "url": h.url,
                    "events": h.events,
                    "status": h.status if hasattr(h, "status") else "active",
                }
                for h in hooks.data
            ]
            print(json.dumps({"data": out}, indent=2))
        except ApiException as e:
            print(json.dumps({"error": str(e)}), file=sys.stderr)
            sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Hostinger Mail API CLI wrapper (Agentic Mail)"
    )
    parser.add_argument("--mailbox-id", default=None,
                        help=f"Mailbox resource ID (default: {MAILBOX_RESOURCE_ID})")
    sub = parser.add_subparsers(dest="command", required=True)

    # account
    p_account = sub.add_parser("account", help="Get authenticated account info")

    # folders
    p_folders = sub.add_parser("folders", help="Folder operations")
    f_sub = p_folders.add_subparsers(dest="folder_command", required=True)
    p_flist = f_sub.add_parser("list", help="List folders")
    p_flist.add_argument("--page", type=int, default=1)
    p_flist.add_argument("--per-page", type=int, default=100)

    # messages
    p_messages = sub.add_parser("messages", help="Message operations")
    m_sub = p_messages.add_subparsers(dest="message_command", required=True)

    # messages list
    p_mlist = m_sub.add_parser("list", help="List messages in a folder")
    p_mlist.add_argument("--folder", default="INBOX")
    p_mlist.add_argument("--page", type=int, default=1)
    p_mlist.add_argument("--per-page", type=int, default=25)
    p_mlist.add_argument("--sort", default="-uid")

    # messages read (text content)
    p_mread = m_sub.add_parser("read", help="Read message text content (marks as seen)")
    p_mread.add_argument("--folder", default="INBOX")
    p_mread.add_argument("--uid", type=int, required=True)

    # messages get (full metadata)
    p_mget = m_sub.add_parser("get", help="Get full message metadata")
    p_mget.add_argument("--folder", default="INBOX")
    p_mget.add_argument("--uid", type=int, required=True)

    # messages send
    p_msend = m_sub.add_parser("send", help="Send an email")
    p_msend.add_argument("--to", required=True, nargs="+", help="Recipient(s)")
    p_msend.add_argument("--subject", required=True)
    p_msend.add_argument("--body", default="", help="Plain-text body")
    p_msend.add_argument("--body-file", default=None, help="Read body from file")
    p_msend.add_argument("--html", default=False, action="store_true", help="Send as HTML")
    p_msend.add_argument("--cc", nargs="+", default=None)
    p_msend.add_argument("--bcc", nargs="+", default=None)
    p_msend.add_argument("--in-reply-to", default=None)

    # messages delete
    p_mdel = m_sub.add_parser("delete", help="Delete messages (permanent)")
    p_mdel.add_argument("--folder", default="INBOX")
    p_mdel.add_argument("--uid", type=int, required=True, nargs="+")

    # messages move
    p_mmove = m_sub.add_parser("move", help="Move messages to another folder")
    p_mmove.add_argument("--folder", default="INBOX", help="Source folder")
    p_mmove.add_argument("--uid", type=int, required=True, nargs="+")
    p_mmove.add_argument("--target", required=True, help="Target folder")

    # messages search
    p_msearch = m_sub.add_parser("search", help="Search messages in a folder")
    p_msearch.add_argument("--folder", default="INBOX")
    p_msearch.add_argument("--from", dest="from_", default=None)
    p_msearch.add_argument("--to", default=None)
    p_msearch.add_argument("--subject", default=None)
    p_msearch.add_argument("--body", default=None)
    p_msearch.add_argument("--flags", nargs="+", default=None)
    p_msearch.add_argument("--before", default=None, help="Before date (ISO)")
    p_msearch.add_argument("--after", default=None, help="After date (ISO)")
    p_msearch.add_argument("--uid-min", type=int, default=None)
    p_msearch.add_argument("--uid-max", type=int, default=None)
    p_msearch.add_argument("--size-min", type=int, default=None)
    p_msearch.add_argument("--size-max", type=int, default=None)
    p_msearch.add_argument("--page", type=int, default=1)
    p_msearch.add_argument("--per-page", type=int, default=25)
    p_msearch.add_argument("--sort", default="-uid")

    # messages flags
    p_mflags = m_sub.add_parser("flags", help="Update message flags")
    p_mflags.add_argument("--folder", default="INBOX")
    p_mflags.add_argument("--uid", type=int, required=True, nargs="+")
    p_mflags.add_argument("--add", dest="add_flags", nargs="+", default=None,
                          help="Flags to add (seen, flagged, etc.)")
    p_mflags.add_argument("--remove", dest="remove_flags", nargs="+", default=None,
                          help="Flags to remove")

    # webhooks
    p_webhooks = sub.add_parser("webhooks", help="Webhook operations")
    w_sub = p_webhooks.add_subparsers(dest="webhook_command", required=True)
    p_wlist = w_sub.add_parser("list", help="List webhooks")

    args = parser.parse_args()

    # Route to handler
    cmd_map = {
        ("account", None): cmd_account,
        ("folders", "list"): cmd_folders_list,
        ("messages", "list"): cmd_messages_list,
        ("messages", "read"): cmd_messages_read,
        ("messages", "get"): cmd_messages_get,
        ("messages", "send"): cmd_messages_send,
        ("messages", "delete"): cmd_messages_delete,
        ("messages", "move"): cmd_messages_move,
        ("messages", "search"): cmd_messages_search,
        ("messages", "flags"): cmd_messages_flags,
        ("webhooks", "list"): cmd_webhooks_list,
    }

    cmd = args.command
    sub_cmd = None
    if cmd == "account":
        sub_cmd = None
    elif cmd == "folders":
        sub_cmd = args.folder_command
    elif cmd == "messages":
        sub_cmd = args.message_command
    elif cmd == "webhooks":
        sub_cmd = args.webhook_command

    handler = cmd_map.get((cmd, sub_cmd))
    if not handler:
        print(f"ERROR: unknown subcommand combination: {args.command}", file=sys.stderr)
        sys.exit(1)
    handler(args)


if __name__ == "__main__":
    main()
