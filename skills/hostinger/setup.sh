#!/bin/bash

# Hostinger Skill Setup Script
# Installs dependencies, configures OpenClaw, and sets up environment

# Check for required tools
if ! command -v npm &> /dev/null; then
  echo "Error: npm is required but not installed. Install Node.js first."
  exit 1
fi

# Step 1: Install Global Dependencies
echo "Installing Hostinger MCP Server..."
npm install -g hostinger-api-mcp --prefix ~/.npm-global

# Step 2: Configure Agentic Mail CLI
echo "Setting up Agentic Mail virtual environment..."
cd scripts/hostinger/email-api || exit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Step 3: Prompt for User Credentials
read -p "Enter your Hostinger API Token (from hPanel): " HOSTINGER_API_TOKEN
read -s -p "Enter your Hostinger SSH Password: " HOSTINGER_SSH_PASSWORD

# Step 4: Create .env File
cat <<EOF > ../config/.env
HOSTINGER_API_TOKEN=$HOSTINGER_API_TOKEN
HOSTINGER_SSH_PASSWORD=$HOSTINGER_SSH_PASSWORD
EOF

# Step 5: Register MCP Server with OpenClaw
echo "Registering Hostinger MCP Server..."
openclaw mcp add hostinger-api \
  --transport stdio \
  --command ~/.npm-global/bin/hostinger-api-mcp \
  --env HOSTINGER_API_TOKEN="$HOSTINGER_API_TOKEN"

# Step 6: Final Instructions
echo ""
echo "Setup complete! Now run:"
echo "  openclaw skills install ./hostinger"
echo "Then test with:"
echo "  openclaw run hostinger domains list"
