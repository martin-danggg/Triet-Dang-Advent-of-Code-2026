#!/usr/bin/env bash
# Dùng: ./tools/new_day.sh 2   -> tạo day02/solve.py và inputs/day02*.txt rỗng
set -euo pipefail
n=$((10#$1)); d=$(printf "%02d" "$n")
root="$(cd "$(dirname "$0")/.." && pwd)"
dir="$root/day$d"
if [ -e "$dir/solve.py" ]; then echo "day$d/solve.py đã tồn tại"; exit 1; fi
mkdir -p "$dir" "$root/inputs"
sed "s/__DAY__/$n/" "$root/template/solve.py" > "$dir/solve.py"
touch "$root/inputs/day${d}.txt" "$root/inputs/day${d}_ex.txt"
echo "Đã tạo day$d/solve.py, inputs/day${d}.txt, inputs/day${d}_ex.txt"
