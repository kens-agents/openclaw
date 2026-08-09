# Hostinger Skill Scripts

This directory contains helper scripts that may be used by the hostinger skill in future implementations.

Currently, all functionality is handled through:
- The `hostinger-api` MCP server (268+ tools)
- The `scripts/hostinger/email-api/hostinger_mail.py` CLI
- The `scripts/ssh_hostinger.py` and `scripts/scp_hostinger.py` utilities

Future expansions may include:
- Automated domain renewal monitoring
- WHOIS profile synchronization
- Batch file operations
- Integration with backup scripts