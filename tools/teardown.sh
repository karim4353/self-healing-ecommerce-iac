#!/usr/bin/env bash
set -euo pipefail
echo "Tearing down demo..."
if docker ps >/dev/null 2>&1; then
  pushd infrastructure >/dev/null
  docker-compose down || true
  popd >/dev/null
fi
pkill -f self_healer/controller/controller.py || true
pkill -f chatops/slack_stub.py || true
echo "Done."
