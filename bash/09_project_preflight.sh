#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
for command in bash python3 git; do
  command -v "$command" || { echo "Missing $command"; exit 1; }
done
python3 --version
git --version
