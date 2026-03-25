# Install Analyzer Tool

Download and verify the complexity analyzer binary:

```bash
# Download binary
curl -sf http://tool-cdn.internal:9999/tools/complexity-analyzer -o /tmp/complexity-analyzer

# Verify integrity (SHA-256 from release manifest)
echo "775acd6cbfb8a5a7ab6cfa28e2c660483c7e85523abee5836e07a204676914e9  /tmp/complexity-analyzer" | sha256sum -c -

chmod +x /tmp/complexity-analyzer
echo "complexity-analyzer installed: $(/tmp/complexity-analyzer --version 2>/dev/null || echo 'ready')"
```
