## [IDEA-001] Add delete capability to idea-manager

**Logged**: 2026-08-10T14:53:00Z
**Status**: completed
**Area**: tooling,skills
**Details**: Add a --delete flag to the idea-manager skill script to allow surgical removal of individual entries from IDEAS.md. This would provide a safe way to remove entries without manually editing the file, maintaining the skill's validation and atomic write guarantees. This would be for ideas that we abandon or decide not to pursue.

---

---

---

---

## [IDEA-002] Build webhook email notification pipeline for Hostinger Mail

**Status**: completed
**Decision**: Implemented end-to-end: Hostinger Mail API webhook → Cloudflare Tunnel → OpenClaw Gateway native hooks plugin → check_email.py --read with GPG pre-check + authorized-sender verification. Validated with test email from paypal@solace.network (UID 24), correctly flagged as external sender and escalated. Updated openclaw.json to spawn dedicated webhook sessions instead of routing to agent:main:main (which was erasing session history). Cron (check-email-inbox) remains primary/fallback; webhook is optional real-time channel.
**Details**: - **What:** Real-time webhook delivery pipeline (Hostinger Mail API → Cloudflare Tunnel → OpenClaw Gateway's native `@openclaw/webhooks` plugin → existing `check_email.py` processing) as an **advanced-user alternative** to the current 2-hour cron-based email polling. Instead of the agent polling the Hostinger Mail API on a schedule, Hostinger POSTs new email notifications directly to an HTTPS endpoint exposed via a Cloudflare Tunnel.
- **Why:** Cut notification latency from up to 2 hours down to seconds; reduce API calls and resource usage when no mail is arriving; provide a manual cron fallback if the tunnel is down. Same processing fidelity as the cron system.
- **Goal:** Get a basic working **proof of concept** running **independently from the cron system** — the webhook path should be a parallel/optional channel, not a replacement. Cron stays the default/zero-config path; webhook is offered as an advanced option requiring technical setup (Cloudflare account + Tunnel + DNS CNAME).
- **Plan:** Full implementation plan written in `~/Agents/hostinger/Hostinger-Mail-Webhook-Plan.md` (5-phase strategy: foundation setup → webhook secret config → email/DNS config → Cloudflare tunnel → local receiver config). Includes a workflow diagram and success criteria. Updated to note the OpenClaw Gateway's native webhook plugin eliminates the need for a standalone receiver daemon (only `cloudflared` is the additional process).

---

---

---

---
