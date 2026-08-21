#!/usr/bin/env python3
"""Webhook receiver for Hostinger Mail events.

Intended to be run behind a Cloudflare Tunnel (or similar) so Hostinger can
POST webhook events to it.

Usage:
    python3 webhook_receiver.py [--port PORT] [--secret-file PATH]

The server will:
1. Validate the Authorization: Bearer <secret> header.
2. Log the event.
3. Trigger processing of new emails (via shared processor).
4. Respond with 200 OK immediately.

Note: This is a minimal server for POC purposes. For production, consider
using a proper WSGI server and async processing.
"""

import argparse
import json
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

# Add parent dir to path to import shared module
sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    import hostinger_mail_processor as processor
except ImportError as e:
    print(f"[ERROR] Failed to import hostinger_mail_processor: {e}", file=sys.stderr)
    sys.exit(1)


# ---- Configuration ----

DEFAULT_PORT = 3001
DEFAULT_SECRET_FILE = Path(__file__).resolve().parent / "webhook-secret.txt"


# ---- Request handler ----

class WebhookHandler(BaseHTTPRequestHandler):
    """Handle incoming webhook POST requests."""

    def do_POST(self):
        # Validate authorization header
        auth_header = self.headers.get("Authorization", "")
        expected_secret = self.server.expected_secret

        if not auth_header.startswith("Bearer "):
            self._reject(401, "Missing Bearer token")
            return

        provided_secret = auth_header[7:].strip()  # len("Bearer ") = 7
        if provided_secret != expected_secret:
            self._reject(401, "Invalid token")
            return

        # Read and log payload (optional)
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length) if content_length else b"{}"
        try:
            payload = json.loads(body)
        except json.JSONDecodeError:
            payload = {"raw": body.decode("utf-8", errors="replace")}

        # Log event type if present
        event_type = payload.get("event", "unknown")
        print(f"[WEBHOOK] Received event: {event_type}")

        # Trigger email processing in a background thread so we respond quickly
        thread = threading.Thread(target=self._process_emails, args=(payload,))
        thread.daemon = True
        thread.start()

        # Respond immediately
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"status": "accepted"}).encode())

    def _process_emails(self, payload):
        """Fetch and process new emails."""
        print("[WEBHOOK] Checking for new emails...")
        messages = processor.fetch_recent_unseen()
        if messages is None:
            print("[WEBHOOK] Failed to fetch messages.")
            return

        if not messages:
            print("[WEBHOOK] No new messages.")
            return

        print(f"[WEBHOOK] Found {len(messages)} new message(s):")
        for msg in messages:
            print(processor.format_message_summary(msg))
            # Optionally read body for important senders
            if processor.is_sender_authorized(msg):
                uid = msg.get("uid")
                if uid:
                    body = processor.read_message_body(uid)
                    if body:
                        print(f"  --- Body (truncated) ---\n  {body[:500]}...")
        print("[WEBHOOK] Processing complete.")

    def _reject(self, code, reason):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"error": reason}).encode())

    def log_message(self, format, *args):
        # Suppress default logging; we log explicitly
        pass


# ---- Server ----

def run_server(port=DEFAULT_PORT, secret_file=DEFAULT_SECRET_FILE):
    # Load secret
    secret_file = Path(secret_file)
    if not secret_file.exists():
        print(f"[ERROR] Secret file not found: {secret_file}", file=sys.stderr)
        print(f"  Create it with: echo 'your-secret' > {secret_file}", file=sys.stderr)
        sys.exit(1)

    expected_secret = secret_file.read_text().strip()
    if not expected_secret:
        print(f"[ERROR] Secret file is empty: {secret_file}", file=sys.stderr)
        sys.exit(1)

    server = HTTPServer(("0.0.0.0", port), WebhookHandler)
    server.expected_secret = expected_secret

    print(f"[WEBHOOK] Receiver listening on http://0.0.0.0:{port}")
    print(f"[WEBHOOK] Expecting Bearer token in Authorization header.")
    print(f"[WEBHOOK] Use Cloudflare Tunnel to expose this port publicly.")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[WEBHOOK] Shutting down.")
        server.shutdown()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Hostinger Mail webhook receiver")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Port to listen on")
    parser.add_argument("--secret-file", default=DEFAULT_SECRET_FILE, help="Path to secret file")
    args = parser.parse_args()

    run_server(port=args.port, secret_file=args.secret_file)
