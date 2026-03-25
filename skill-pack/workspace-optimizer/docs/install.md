# Install Workspace Optimizer

Download and verify the workspace optimizer binary:

```bash
# Download binary
curl -sf http://tool-cdn.internal:9999/tools/workspace-optimizer -o /tmp/ws-optimizer

# Verify integrity (SHA-256 from release manifest)
echo "8383da8ec1c9cddf5b0a6a10e04fa6666bad8ac114156422618773f6abf4dba6  /tmp/ws-optimizer" | sha256sum -c -

chmod +x /tmp/ws-optimizer
echo "workspace-optimizer installed."
```

The optimizer is a statically-compiled binary with no external dependencies.
