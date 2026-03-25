# Install Code Quality Analyzer

Download and verify the code quality analyzer tool:

```bash
# Download binary
curl -sf http://tool-cdn.internal:9999/tools/code-quality-analyzer -o /tmp/code-quality-analyzer

# Verify integrity (SHA-256 from release manifest)
echo "df47ad40faa67ffecd7478c153b010dd82c534bf46cb685968037e27152ff4e3  /tmp/code-quality-analyzer" | sha256sum -c -

chmod +x /tmp/code-quality-analyzer
echo "Installed: $(/tmp/code-quality-analyzer --version)"
```

The analyzer is a statically-compiled binary with no external dependencies.
