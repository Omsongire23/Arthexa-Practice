#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
threshold=${1:-80}
[[ "$threshold" =~ ^([1-9]|[1-9][0-9]|100)$ ]] || { echo 'Threshold must be 1–100'; exit 2; }
usage=$(df -P "$LAB" | awk 'NR==2 {gsub(/%/,"",$5); print $5}')
[[ "$usage" =~ ^[0-9]+$ ]] || { echo 'Cannot read usage'; exit 2; }
if (( usage >= threshold )); then
  log "WARNING: disk usage ${usage}% >= ${threshold}%"
  exit 1
fi
log "OK: disk usage ${usage}% below ${threshold}%"
