#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
{
  date -Is
  uname -sr
  uptime
  free -h
  df -h "$LAB"
  printf '\nTop processes by CPU (names only):\n'
  ps -eo pid,comm,%cpu,%mem --sort=-%cpu | sed -n '1,11p'
} | tee "$LAB/reports/health.txt"
