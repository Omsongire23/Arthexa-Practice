#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
file="$LAB/logs/app.log"
[[ -f "$file" ]] || { echo 'Run 00_setup_lab.sh first'; exit 1; }
{
  echo 'Severity counts'
  awk '{print $3}' "$file" | sort | uniq -c
  echo 'Error lines:'
  grep -in ERROR "$file" || true
  echo 'Total lines:'
  wc -l < "$file"
} | tee "$LAB/reports/log-analysis.txt"
