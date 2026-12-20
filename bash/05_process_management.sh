#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
sleep 120 &
pid=$!
trap 'kill -TERM "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true' EXIT
ps -p "$pid" -o pid,ppid,stat,etime,comm
kill -TERM "$pid"
wait "$pid" 2>/dev/null || true
trap - EXIT
log "Own background process stopped"
