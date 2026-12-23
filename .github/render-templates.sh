#!/usr/bin/env bash
# Render every project template with the workspace's Quarto and Python.
# Usage: bash .github/render-templates.sh html|typst
# Used by .github/workflows/fresh-copy-check.yml; run it locally the same way.
set -euo pipefail
format="${1:?usage: render-templates.sh html|typst}"

# Templates that cannot render on a fresh copy yet.
skip=(
  # TODO(#3): needs the baseball database (lahmansbaseballdb.sqlite), which the
  # helper from #3 will download. Remove from this list once #3 lands.
  "projects/unit3/unit3_task1_template.qmd"
  # TODO(#3): needs the baseball database, AND its starter cell runs an empty SQL
  # query that errors even with the database present (a template-content fix on
  # the course website). Remove once both are fixed.
  "projects/unit3/unit3_task2_template.qmd"
)

failed=0
while IFS= read -r qmd; do
  for s in "${skip[@]}"; do
    if [[ "$qmd" == "$s" ]]; then echo "SKIP  $qmd"; continue 2; fi
  done
  echo "::group::$format  $qmd"
  if uv run --locked quarto render "$qmd" --to "$format"; then
    echo "::endgroup::"; echo "OK    $qmd"
  else
    echo "::endgroup::"; echo "FAIL  $qmd"; failed=1
  fi
done < <(find projects -name '*.qmd' | sort)

exit "$failed"
