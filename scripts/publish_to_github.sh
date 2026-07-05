#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   1. Install GitHub CLI: https://cli.github.com/
#   2. Run: gh auth login
#   3. From repository root:
#      bash scripts/publish_to_github.sh <github-username-or-org> context-intelligence-agent-kit

OWNER="${1:-}"
REPO="${2:-context-intelligence-agent-kit}"

if [[ -z "$OWNER" ]]; then
  echo "Usage: bash scripts/publish_to_github.sh <github-username-or-org> [repo-name]"
  exit 1
fi

git init
git add .
git commit -m "Initial release: Context Intelligence Agent Kit"

gh repo create "$OWNER/$REPO" --public --source=. --remote=origin --push

echo "Published to https://github.com/$OWNER/$REPO"
