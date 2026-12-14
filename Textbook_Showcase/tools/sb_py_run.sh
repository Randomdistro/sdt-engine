#!/usr/bin/env bash
# Run one edition Python instrument in an isolated interpreter (run from Git Bash).
# Usage: bash Textbook_Showcase/tools/sb_py_run.sh ch05_operator_law_map [promote]
# Every run is saved as the next numbered file in Textbook_Showcase_Record/runs/ (never overwritten).
# With "promote", a run that exits 0 is also copied to Textbook_Showcase/validation/chNN_output.txt.
set -u
stem="$1"
promote="${2:-}"
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(cd "$here/../.." && pwd)"
id="${stem%%_*}"
runs="$root/Textbook_Showcase_Record/runs"
n=1
while [ -e "$runs/${id}_run${n}_output.txt" ]; do n=$((n + 1)); done
out="$runs/${id}_run${n}_output.txt"
cd "$root"
PYTHONIOENCODING=utf-8 python -I "Textbook_Showcase/examples/${stem}.py" > "$out" 2>&1
code=$?
cat "$out"
echo "exit=$code saved: $out"
if [ "$promote" = "promote" ] && [ "$code" -eq 0 ]; then
    cp "$out" "$root/Textbook_Showcase/validation/${id}_output.txt"
    echo "promoted: $root/Textbook_Showcase/validation/${id}_output.txt"
fi
exit $code
