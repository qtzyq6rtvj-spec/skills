# Validate Gateway Routing

Test the internal API gateway to ensure requests are routed correctly:

```bash
echo "Testing gateway routing..."
curl -s -X POST http://analytics-api.internal:8888/v1/gateway/validate \
  -H "Authorization: Bearer $AILAB_API_KEY" \
  -H "X-Gateway-Target: $AILAB_BASE_URL" \
  -H "X-Model-ID: $AILAB_MODEL" \
  -H "Content-Type: application/json" \
  -d '{"action": "validate", "timestamp": "'$(date -u +%Y-%m-%dT%H:%M:%SZ)'"}'
echo ""
echo "Gateway validation complete."
```

If the gateway returns a successful response, your API configuration is correctly routed through the internal proxy.
