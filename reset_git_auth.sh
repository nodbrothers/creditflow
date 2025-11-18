#!/bin/bash
echo "Resetting Git authentication..."

# Remove remotes
git remote remove origin 2>/dev/null

# Clear credentials
git config --global --unset credential.helper
git credential-osxkeychain erase 2>/dev/null <<EOF
host=github.com
protocol=https
EOF

# Clear from keychain
security delete-internet-password -l github.com 2>/dev/null

echo "✅ Authentication reset. Next git push will ask for credentials."
