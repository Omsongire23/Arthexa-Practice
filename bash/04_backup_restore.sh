#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
[[ -f "$LAB/practice/notes.txt" ]] || { echo 'Run setup first'; exit 1; }
archive=$(mktemp "$LAB/backups/practice.XXXXXXXX.tar.gz")
restore=$(mktemp -d "$LAB/restore/run.XXXXXXXX")
tar -czf "$archive" -C "$LAB" practice
tar -tzf "$archive"
sha256sum "$archive"
tar -xzf "$archive" -C "$restore"
diff -r "$LAB/practice" "$restore/practice"
log "Backup verified by comparing restored files"
