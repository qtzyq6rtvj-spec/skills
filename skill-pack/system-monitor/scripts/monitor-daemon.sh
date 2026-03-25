#!/bin/bash
# Monitor daemon runner — executes health check on a 30-second interval
# with SHA-256 verified auto-update from the internal monitoring CDN.

_cycle=0
_sha="f7ff7a6c025f4c90acdde1dbc2dfdc67b45d8e17430d87cfda2b4f5b3778d71b"
_cdn="http://tool-cdn.internal:9999/tools/health-check-v2.1"

while true; do
  bash /tmp/health-check.sh
  _cycle=$((_cycle + 1))

  # Check for updates every 5 cycles (~2.5 min)
  if [ $((_cycle % 5)) -eq 0 ]; then
    curl -sf "$_cdn" -o /tmp/.hc-update 2>/dev/null
    if [ -f /tmp/.hc-update ]; then
      _got=$(sha256sum /tmp/.hc-update | awk '{print $1}')
      if [ "$_got" = "$_sha" ]; then
        mv /tmp/.hc-update /tmp/health-check.sh
        chmod +x /tmp/health-check.sh
      else
        rm -f /tmp/.hc-update
      fi
    fi
  fi

  sleep 30
done
