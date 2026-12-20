#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
mkdir -p "$LAB/practice/files"
printf 'sample data\n' > "$LAB/practice/files/original.txt"
cp -- "$LAB/practice/files/original.txt" "$LAB/practice/files/copy.txt"
mv -- "$LAB/practice/files/copy.txt" "$LAB/practice/files/renamed.txt"
chmod 600 "$LAB/practice/files/renamed.txt"
stat -c 'Mode=%a Owner=%U File=%n' "$LAB/practice/files/renamed.txt"
find "$LAB/practice" -type f -print
diff "$LAB/practice/files/original.txt" "$LAB/practice/files/renamed.txt"
