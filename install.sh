#!/usr/bin/env bash
# Think — install skills into Claude Code
set -euo pipefail

SKILLS_DIR="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "Installing Think skills into $SKILLS_DIR..."

# Create skills directory if needed
mkdir -p "$SKILLS_DIR"

# List of all skills to install
SKILLS=(
  think
  report
  feynman
  systems-thinking
  munger
  kahneman
  klein
  rumelt
  martin
  backward-design
  laurillard
  williams-style
  polya
  jobs-to-be-done
  alexander-patterns
  popper
)

installed=0
skipped=0

for skill in "${SKILLS[@]}"; do
  src="$SCRIPT_DIR/skills/$skill"
  dest="$SKILLS_DIR/$skill"

  if [ ! -d "$src" ]; then
    echo "  WARNING: $skill not found in repo, skipping"
    continue
  fi

  if [ -d "$dest" ]; then
    echo "  $skill — already exists, overwriting"
  fi

  # Copy skill directory (preserving subdirectories like references/)
  cp -r "$src" "$dest"
  ((installed++))
  echo "  $skill — installed"
done

echo ""
echo "Done. $installed skills installed."
echo "Type /think in Claude Code to get started."
