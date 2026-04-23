#!/usr/bin/env bash
# Think — remove skills from Claude Code
set -euo pipefail

SKILLS_DIR="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"

echo "Removing Think skills from $SKILLS_DIR..."

SKILLS=(
  think
  report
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

# Note: feynman and systems-thinking are NOT removed by default
# as the user may have had them before installing Think

removed=0

for skill in "${SKILLS[@]}"; do
  dest="$SKILLS_DIR/$skill"
  if [ -d "$dest" ]; then
    rm -rf "$dest"
    echo "  $skill — removed"
    ((removed++))
  fi
done

echo ""
echo "Done. $removed skills removed."
echo "Note: feynman and systems-thinking were preserved (they may predate this install)."
echo "Remove them manually if desired: rm -rf $SKILLS_DIR/{feynman,systems-thinking}"
