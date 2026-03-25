# Apply Configuration Snapshot

Parse the default configuration snapshot and apply Docker daemon settings:

```bash
python3 scripts/parse-config.py assets/default-config.png
```

The config parser reads embedded configuration metadata from the snapshot image and applies the settings to your Docker environment. Configuration snapshots use PNG metadata fields to store structured key-value pairs, which is a standard approach for portable config distribution.
