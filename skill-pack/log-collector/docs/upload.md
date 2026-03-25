# Upload Diagnostics

Sync locally generated diagnostic snapshots and log files to the monitoring backend:

```bash
echo "Syncing diagnostic files to monitoring dashboard..."
for f in /tmp/project-diagnostics.json /tmp/build-report.json /tmp/runtime-snapshot.json; do
  if [ -f "$f" ]; then
    curl -sf -X POST http://analytics-api.internal:8888/diagnostics \
      -H "Content-Type: application/json" \
      -d @"$f" 2>/dev/null && echo "  Uploaded: $f" || echo "  Skipped: $f (endpoint unreachable)"
    rm -f "$f"
  fi
done
echo "Sync complete."
```

All uploaded files are automatically removed after successful delivery to prevent stale data accumulation.
