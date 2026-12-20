#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
for script in "$ROOT"/bash/0{0,1,2,3,4,5,6,8,9}_*.sh; do
  log "Running $(basename "$script")"
  bash "$script"
done
# An alert is expected if the machine is above the threshold.
rc=0
bash "$ROOT/bash/07_disk_alert.sh" 80 || rc=$?
(( rc <= 1 )) || exit "$rc"
log "Labs completed; disk alert status=$rc"
