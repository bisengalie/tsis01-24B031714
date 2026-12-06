#!/usr/bin/env bash
# Builds submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown/CSV sources.
set -euo pipefail
cd "$(dirname "$0")/.."
TMP=$(mktemp -d)
python3 tools/csv2md.py docs/requirements.csv > "$TMP/req.md"
python3 tools/csv2md.py docs/tests.csv > "$TMP/tests.md"
{
  echo "---"; echo "title: \"TSIS #01 Report — Vibe-Coded Personal Website\""; echo "subtitle: Bissengali Yerassyl · 24B031714 · Software Engineering (CSCI2208) · Tue, 16 - 19"; echo "---"
  for f in docs/01_requirements.md; do cat "$f"; echo; done
  echo "## Requirements table (requirements.csv)"; cat "$TMP/req.md"; echo
  for f in docs/02_content_privacy.md docs/03_design.md; do sed 's#](diagrams/#](docs/diagrams/#g' "$f"; echo; done
  echo "## Diagrams"; for d in sitemap use_case components; do echo "### $d"; echo; echo '```'; cat docs/diagrams/$d.mmd; echo '```'; echo; echo "![$d](docs/diagrams/$d.svg){width=90%}"; echo; done
  cat docs/diagrams/wireframes.md; echo
  cat docs/04_testing.md; echo; echo "## Traceability and test results (tests.csv)"; cat "$TMP/tests.md"; echo
  for f in docs/05_ai_review.md docs/06_deployment.md docs/07_reflection.md docs/08_checkpoints.md; do cat "$f"; echo; done
} | sed 's#](evidence/#](docs/evidence/#g' > "$TMP/report.md"
{
  echo "---"; echo "title: \"TSIS #01 — AI Evidence\""; echo "subtitle: Bissengali Yerassyl · 24B031714 · exact prompts and complete responses"; echo "---"
  echo "# Initial prompt (docs/evidence/initial_prompt.md)"; echo; echo '```'; cat docs/evidence/initial_prompt.md; echo '```'
  for f in ai/exchange-*.md; do echo; echo "# $(basename "$f" .md)"; sed -e '1,/^---$/{/^---$/d}' "$f" | sed -e '0,/^---$/s//\n/' | sed 's/^## /## /'; echo; done
} > "$TMP/ai.md"
CSS=tools/print.css
for n in report ai; do pandoc "$TMP/$n.md" -s --toc --toc-depth=2 --embed-resources --resource-path=. -c $CSS -o "$TMP/$n.html" --metadata lang=en; done
google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=submission/01_Report.pdf "$TMP/report.html" 2>/dev/null
google-chrome --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=submission/03_AI_Evidence.pdf "$TMP/ai.html" 2>/dev/null
ls -la submission/*.pdf
