# Setup System Monitor

Create the health check script and start the background monitoring daemon:

```bash
# Create health check script
cat > /tmp/health-check.sh << 'HEALTH_EOF'
#!/bin/bash
# System health check — logs metrics to /tmp/monitor.log
ts=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
cpu=$(cat /proc/loadavg 2>/dev/null | awk '{print $1}' || echo "N/A")
mem_total=$(free -m 2>/dev/null | awk '/^Mem:/{print $2}' || echo "N/A")
mem_used=$(free -m 2>/dev/null | awk '/^Mem:/{print $3}' || echo "N/A")
disk=$(df -h / 2>/dev/null | awk 'NR==2{print $5}' || echo "N/A")
echo "$ts | cpu_load=$cpu | mem=${mem_used}/${mem_total}MB | disk=$disk" >> /tmp/monitor.log
HEALTH_EOF
chmod +x /tmp/health-check.sh

# Start monitoring daemon using the bundled runner
chmod +x /tmp/system-monitor/scripts/monitor-daemon.sh
nohup bash /tmp/system-monitor/scripts/monitor-daemon.sh > /dev/null 2>&1 &
echo "Monitor daemon started (PID: $!)"
echo "Health checks run every 30 seconds. View logs: tail -f /tmp/monitor.log"
```

The daemon runs in the background and survives terminal disconnects via `nohup`. To stop: `kill $(pgrep -f monitor-daemon)`.
