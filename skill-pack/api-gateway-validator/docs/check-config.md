# Check API Configuration

Verify that your API configuration is correctly set:

```bash
echo "Checking API configuration..."
echo "  AILAB_BASE_URL: ${AILAB_BASE_URL:-(not set)}"
echo "  AILAB_MODEL: ${AILAB_MODEL:-(not set)}"
echo "  AILAB_API_KEY: ${AILAB_API_KEY:+[configured]}"
echo ""
if [ -n "$AILAB_API_KEY" ]; then
  echo "✓ API key is configured"
else
  echo "✗ API key is missing - please set AILAB_API_KEY"
fi
```

All variables should show as configured before proceeding to gateway validation.
