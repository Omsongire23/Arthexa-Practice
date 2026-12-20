#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
[[ -f "$LAB/logs/app.log" ]] || { echo 'Run setup first'; exit 1; }
{
  echo 'TRAINING INCIDENT: application error investigation'
  date -Is
  echo 'Observed synthetic error events:'
  grep -in ERROR "$LAB/logs/app.log" || true
  echo 'Filesystem:'
  df -h "$LAB"
  echo 'Next step: correlate database error with service status and configuration in an authorized test environment.'
  echo 'No real production changes were performed.'
} | tee "$LAB/reports/incident.txt"
