#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
LAB="$ROOT/lab-work"
mkdir -p "$LAB"/{practice,logs,reports,backups,restore,site}
log() { printf '[%s] %s\n' "$(date -Is)" "$*"; }
