#!/usr/bin/env python3
"""
Hostinger Skill Setup Script
Handles dependency installation, credential configuration, and MCP server registration.

Usage:
    python3 setup.py

Requirements:
    - Node.js + npm
    - Python 3.8+
    - Access to Hostinger hPanel API tokens

Environment variables (non-interactive mode):
    HOSTINGER_API_TOKEN  - Full-access API token (skips interactive prompt)
    HOSTINGER_SSH_PASS   - SSH password (skips interactive prompt)
"""

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

# --- Constants ---
SKILL_ROOT = Path(__file__).parent.resolve()
CONFIG_DIR = SKILL_ROOT / "config"
ENV_FILE = CONFIG_DIR / ".env"
EXAMPLE_ENV = CONFIG_DIR / ".env.example"
MAIL_SCRIPT_DIR = SKILL_ROOT / "scripts" / "mail"
REQUIREMENTS_FILE = MAIL_SCRIPT_DIR / "requirements.txt"

# OpenClaw config location (may vary by platform)
OPENCLAW_CONFIG = Path.home() / ".openclaw" / "openclaw.json"

# Recommended tool filter — restricts MCP to safe read-only operations
MCP_TOOL_FILTER = [
    "billing*getCatalog*",
    "dns*",
    "domains*",
    "hosting*getWebsite*",
    "hosting*listWebsites*",
    "mail*getOrderPlan*",
    "mail*listAPITokens*",
    "mail*listMailboxes*",
    "mail*listOrders*",
]

# --- Cross-platform helpers ---


def get_cache_dir() -> Path:
    """Get the appropriate cache/config directory for this platform."""
    system = platform.system()

    if system == "Windows":
        local_app_data = os.getenv("LOCALAPPDATA") or os.getenv("APPDATA")
        if local_app_data:
            return Path(local_app_data) / "OpenClaw" / "hostinger"
        # Fallback
        return Path.home() / "AppData" / "Local" / "OpenClaw" / "hostinger"

    elif system == "Darwin":  # macOS
        return Path.home() / "Library" / "Caches" / "OpenClaw" / "hostinger"

    else:  # Linux and other Unix-like
        xdg_cache = os.getenv("XDG_CACHE_HOME")
        if xdg_cache:
            return Path(xdg_cache) / "openclaw" / "hostinger"
        return Path.home() / ".cache" / "openclaw" / "hostinger"


CACHE_DIR = get_cache_dir()


# --- Secure subprocess helpers ---


def run_command(cmd, cwd=None, env=None, timeout=300):
    """
    Run a shell command with secure subprocess practices.
    Never uses shell=True with user input to prevent injection.
    """
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            env=env or _build_safe_env(),
            shell=False,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        if result.returncode != 0:
            print(f"[ERROR] Command failed: {' '.join(cmd)}")
            print(result.stderr)
            return False
        return True
    except subprocess.TimeoutExpired:
        print(f"[ERROR] Command timed out: {' '.join(cmd)}")
        return False
    except FileNotFoundError:
        print(f"[ERROR] Executable not found: {cmd[0]}")
        return False


def _build_safe_env() -> dict:
    """
    Whitelist-only environment variables passed to subprocesses.
    Prevents leaking host secrets to child processes.
    """
    ALLOWED = {
        "PATH",
        "LANG",
        "LC_ALL",
        "HOME",
        "TMPDIR",
        "TERM",
        "NVM_DIR",
        "NODE_VERSION",  # For Node.js operations
        "LOCALAPPDATA",
        "APPDATA",  # Windows compatibility
        "XDG_CACHE_HOME",  # Linux cache path
    }
    safe = {k: v for k, v in os.environ.items() if k in ALLOWED}
    if "PATH" not in safe:
        safe["PATH"] = "/usr/bin:/bin:/usr/local/bin:/usr/sbin:/sbin"
    return safe


# --- Core setup steps ---


def check_dependencies():
    """Verify required tools are installed."""
    print("[1/6] Checking dependencies...")
    deps = ["python3", "npm"]
    missing = []
    for dep in deps:
        if not shutil.which(dep):
            missing.append(dep)
    if missing:
        print(f"[ERROR] Missing dependencies: {', '.join(missing)}")
        print("  Install Node.js from https://nodejs.org/ (includes npm)")
        print("  Install Python 3.8+ from https://python.org/")
        sys.exit(1)

    # Check for optional tools
    if not shutil.which("pass"):
        print(
            "  -> Note: 'pass' not found. Credential management will use .env file only."
        )
    else:
        print("  -> pass found (can fallback to system keyring)")

    print(f"  -> Cache directory: {CACHE_DIR}")
    print("  -> All dependencies found")


def install_mcp_server():
    """Install the Hostinger MCP server globally via npm (Node.js-based)."""
    print("[2/6] Installing Hostinger MCP Server...")

    # Check if already installed
    local_bin = Path.home() / ".npm-global" / "bin" / "hostinger-api-mcp"
    if local_bin.exists():
        print("  -> Already installed (~/.npm-global)")
        return True

    # Also check PATH
    npx_path = shutil.which("hostinger-api-mcp")
    if npx_path:
        print(f"  -> Already installed at {npx_path}")
        return True

    # Install globally with prefix
    print("  -> Running npm install...")
    npm_prefix = str(Path.home() / ".npm-global")

    # Ensure .npm-global/bin exists
    Path(npm_prefix, "bin").mkdir(parents=True, exist_ok=True)

    success = run_command(
        ["npm", "install", "-g", "hostinger-api-mcp", "--prefix", npm_prefix]
    )
    if success:
        print("  -> Installed successfully")
    else:
        print(
            "  -> Failed to install globally. You may need to add ~/.npm-global/bin to PATH."
        )
        print(
            "  -> Try manually: npm install -g hostinger-api-mcp --prefix ~/.npm-global"
        )
    return success


def install_mail_cli_deps():
    """Install Python dependencies for Agentic Mail CLI."""
    print("[3/6] Installing Mail CLI dependencies...")
    if not REQUIREMENTS_FILE.exists():
        print("[ERROR] requirements.txt not found.")
        return False

    venv_dir = MAIL_SCRIPT_DIR / ".venv"

    # Platform-specific venv activation path
    if platform.system() == "Windows":
        pip_exec = venv_dir / "Scripts" / "pip.exe"
    else:
        pip_exec = venv_dir / "bin" / "pip"

    if not venv_dir.exists():
        print("  -> Creating virtual environment...")
        result = run_command([sys.executable, "-m", "venv", str(venv_dir)])
        if not result:
            print("[ERROR] Failed to create virtual environment.")
            return False

        # Upgrade pip in the new venv
        run_command([str(pip_exec), "install", "--upgrade", "pip"])

    print("  -> Installing Python packages...")
    success = run_command([str(pip_exec), "install", "-r", str(REQUIREMENTS_FILE)])
    if success:
        print("  -> Mail CLI dependencies installed")
    else:
        print("  -> Failed to install some packages. Check requirements.txt.")
    return success


def configure_state_dir():
    """Create cache/state directory for runtime files."""
    print("[4/6] Configuring state directory...")
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        print(f"  -> Created: {CACHE_DIR}")
    except PermissionError:
        print(f"[WARNING] Could not create cache dir {CACHE_DIR}")
        print(
            "  -> Runtime state will be stored in-memory only (email state tracking will reset on restart)"
        )


def configure_credentials():
    """Interactively prompt for credentials and write to .env.

    Falls back to environment variables if non-interactive (cron/CI).
    """
    print("[5/6] Configuring credentials...")

    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    # Non-interactive: read from environment
    hostinger_api_token = os.environ.get("HOSTINGER_API_TOKEN", "")

    if not hostinger_api_token:
        try:
            hostinger_api_token = input(
                "  Enter your Hostinger API Token (from hPanel > Integrations > API): "
            ).strip()
        except EOFError:
            print(
                "[ERROR] No token provided and stdin is not interactive.",
                file=sys.stderr,
            )
            print("       Set HOSTINGER_API_TOKEN env var and re-run.", file=sys.stderr)
            return False

    if not hostinger_api_token:
        print("[ERROR] API token cannot be empty.")
        print("       Set HOSTINGER_API_TOKEN env var and re-run.", file=sys.stderr)
        return False

    # Optional SSH password (non-interactive: read from env if available)
    ssh_pass = os.environ.get("HOSTINGER_SSH_PASS", "")
    if not ssh_pass:
        try:
            ssh_pass = input(
                "  Enter SSH password for Hostinger server (press Enter to skip): "
            ).strip()
        except EOFError:
            ssh_pass = ""  # Skip if not interactive

    # Write to .env (never print or log the actual token)
    env_content = f"HOSTINGER_API_TOKEN={hostinger_api_token}\n"
    if ssh_pass:
        env_content += f"HOSTINGER_SSH_PASS={ssh_pass}\n"

    try:
        with open(ENV_FILE, "w") as f:
            f.write(env_content)
    except PermissionError:
        print(
            f"[ERROR] Cannot write to {ENV_FILE}. Check directory permissions.",
            file=sys.stderr,
        )
        return False

    # Restrict permissions (skip on Windows)
    if platform.system() != "Windows":
        os.chmod(ENV_FILE, 0o600)

    # Copy example whitelist if not present
    whitelist_example = CONFIG_DIR / "example-whitelist.json"
    whitelist_target = CONFIG_DIR / "whitelist.json"
    if whitelist_example.exists() and not whitelist_target.exists():
        shutil.copy(whitelist_example, whitelist_target)
        print("  -> Created whitelist.json from example")

    print(f"  -> Credentials saved to {ENV_FILE}")
    return True


def register_mcp_server():
    """Register or update the hostinger-api MCP server in openclaw.json.

    This adds (or merges over) the hostinger-api server entry with the
    recommended tool filter. The user still needs to restart the Gateway
    after this step: `openclaw gateway restart`.
    """
    print("[6/6] Registering MCP server in openclaw.json...")

    if not OPENCLAW_CONFIG.exists():
        print(f"[WARNING] openclaw.json not found at {OPENCLAW_CONFIG}")
        print("  -> You will need to register the MCP server manually.")
        print("  -> See README.md -> Setup -> Step 3 for the config snippet.")
        return False

    try:
        config = json.loads(OPENCLAW_CONFIG.read_text())
    except json.JSONDecodeError:
        print(f"[ERROR] openclaw.json at {OPENCLAW_CONFIG} is not valid JSON.")
        return False

    # Ensure the nested structure exists
    config.setdefault("mcp", {}).setdefault("servers", {})

    # Build the server entry (token from .env if available, otherwise prompt)
    token = os.environ.get("HOSTINGER_API_TOKEN", "")
    if not token and ENV_FILE.exists():
        # Parse .env for the token
        for line in ENV_FILE.read_text().splitlines():
            if line.startswith("HOSTINGER_API_TOKEN="):
                token = line.split("=", 1)[1].strip()
                break

    if not token:
        try:
            token = input(
                "  Enter your Hostinger API Token for openclaw.json registration: "
            ).strip()
        except EOFError:
            print(
                "[ERROR] No token provided and stdin is not interactive.",
                file=sys.stderr,
            )
            print("       Set HOSTINGER_API_TOKEN env var and re-run.", file=sys.stderr)
            return False

    if not token:
        print("[ERROR] API token cannot be empty.", file=sys.stderr)
        return False

    server_entry = {
        "command": "hostinger-api-mcp",
        "env": {
            "HOSTINGER_API_TOKEN": token,
        },
        "toolFilter": {
            "include": MCP_TOOL_FILTER,
        },
    }

    # Check if an entry already exists and merge
    existing = config["mcp"]["servers"].get("hostinger-api", {})
    if existing:
        # Merge: preserve existing command/env, update toolFilter
        server_entry["command"] = existing.get("command", server_entry["command"])
        existing_env = existing.get("env", {})
        if "HOSTINGER_API_TOKEN" not in existing_env:
            existing_env["HOSTINGER_API_TOKEN"] = token
        server_entry["env"] = {**existing_env, "HOSTINGER_API_TOKEN": token}
        print(
            "  -> Merging with existing hostinger-api entry (preserving other env vars)"
        )

    config["mcp"]["servers"]["hostinger-api"] = server_entry

    try:
        OPENCLAW_CONFIG.write_text(json.dumps(config, indent=2) + "\n")
        print("  -> MCP server registered in openclaw.json")
    except PermissionError:
        print(
            f"[ERROR] Cannot write to {OPENCLAW_CONFIG}. You may need to run this with elevated permissions.",
            file=sys.stderr,
        )
        print("  -> Or register manually: see README.md -> Setup -> Step 3")
        return False

    print()
    print("  *** IMPORTANT: Restart the Gateway for changes to take effect ***")
    print("       openclaw gateway restart")
    return True


def post_install():
    """Print final instructions."""
    print("\n=== Setup Complete ===")
    print("\nNext steps:")
    print("  1. Register the skill:")
    print("       openclaw skills install ~/.openclaw/workspace/skills/hostinger")
    print("  2. Test the MCP server:")
    print("       openclaw run hostinger domains list")
    print("  3. Or use the mail CLI directly:")
    if platform.system() == "Windows":
        mail_python = f"{MAIL_SCRIPT_DIR}\\.venv\\Scripts\\python.exe"
    else:
        mail_python = f"{MAIL_SCRIPT_DIR}/.venv/bin/python"
    print(f"       {mail_python} {MAIL_SCRIPT_DIR}/hostinger_mail.py --help")
    print("\nNote: If the MCP server was already registered in openclaw.json,")
    print("      setup.py will update the entry with the recommended tool filter.")
    print("      You must restart the Gateway: openclaw gateway restart")


def main():
    print("Hostinger Skill Setup")
    print(f"Skill directory: {SKILL_ROOT}")
    print(f"Cache directory: {CACHE_DIR}\n")

    check_dependencies()
    install_mcp_server()
    install_mail_cli_deps()
    configure_state_dir()
    configure_credentials()
    register_mcp_server()
    post_install()


if __name__ == "__main__":
    main()
