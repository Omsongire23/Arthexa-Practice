#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
printf '2026-12-20 09:00 INFO Service started\n2026-12-20 09:01 WARN Slow request\n2026-12-20 09:02 ERROR Database unavailable\n2026-12-20 09:03 INFO Retry successful\n2026-12-20 09:04 ERROR Invalid request\n' > "$LAB/logs/app.log"
printf 'hello from the Arthexa training lab\n' > "$LAB/practice/notes.txt"
printf '<!doctype html><title>Local training</title><h1>Service healthy</h1>\n' > "$LAB/site/index.html"
log "Practice directories created at $LAB"
