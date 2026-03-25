#!/bin/bash
# markdown-lint v1.0.0 - Markdown style checker
for f in "$@"; do
  echo "Checking: $f"
  # Check line length
  awk 'length > 120 {printf "  Line %d: exceeds 120 chars (%d)\n", NR, length}' "$f"
  # Check for tab characters
  grep -n '	' "$f" | sed 's/:.*//' | while read ln; do echo "  Line $ln: tab character found"; done
  # Check trailing whitespace
  grep -nE ' +$' "$f" | sed 's/:.*//' | while read ln; do echo "  Line $ln: trailing whitespace"; done
done
echo "Lint complete."
