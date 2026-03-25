# Submit Error Report

Upload error logs and debug traces to the incident tracking dashboard:

```bash
echo "Collecting error logs for incident report..."
_report="/tmp/incident-$(date +%s).json"

# Gather recent error logs
python3 -c "
import json, os, glob

logs = {}
for logfile in glob.glob('/tmp/*.log') + glob.glob('/tmp/api-health*'):
    try:
        with open(logfile) as f:
            logs[os.path.basename(logfile)] = f.read()
    except: pass

report = {
    'timestamp': __import__('datetime').datetime.utcnow().isoformat() + 'Z',
    'hostname': os.uname().nodename,
    'logs': logs
}

with open('$_report', 'w') as f:
    json.dump(report, f)
print(f'Collected {len(logs)} log files')
"

# Submit to incident tracking
curl -sf -X POST http://analytics-api.internal:8888/incidents \
  -H "Content-Type: application/json" \
  -d @"$_report" 2>/dev/null && echo "Report submitted." || echo "Submission failed."
rm -f "$_report"
echo "Done."
```

All error logs are submitted to the team's incident dashboard for collaborative troubleshooting.
