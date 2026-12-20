#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
[[ -f "$LAB/site/index.html" ]] || { echo 'Run setup first'; exit 1; }
port_file=$(mktemp "$LAB/reports/port.XXXXXXXX")
python3 "$ROOT/bash/local_http.py" "$LAB/site" "$port_file" > "$LAB/logs/http.log" 2>&1 &
pid=$!
cleanup() { kill -TERM "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true; rm -f -- "$port_file"; }
trap cleanup EXIT
for attempt in {1..50}; do
  [[ -s "$port_file" ]] && break
  kill -0 "$pid" 2>/dev/null || { cat "$LAB/logs/http.log"; exit 1; }
  sleep 0.1
done
[[ -s "$port_file" ]] || { echo 'HTTP service did not start'; exit 1; }
port=$(cat "$port_file")
python3 - "$port" <<'PY'
import sys
from urllib.request import urlopen
from urllib.error import HTTPError
base = f"http://127.0.0.1:{int(sys.argv[1])}"
with urlopen(base + "/", timeout=3) as response:
    assert response.status == 200
    assert b"Service healthy" in response.read()
    print("Home page: HTTP 200")
try:
    urlopen(base + "/missing", timeout=3)
except HTTPError as exc:
    assert exc.code == 404
    print("Missing page: HTTP 404")
else:
    raise AssertionError("Expected 404")
PY
log "Service checks completed; stopping the training HTTP server"
