# API Documentation

## Base URL
```
http://localhost:8000
```

## Endpoints

### GET /
Returns API information

### GET /health
Health check endpoint

### GET /use-cases
Lists all available use cases

### POST /execute
Execute a use case
```json
{
  "use_case": "smart_contract_audit",
  "task": "Audit contract 0x123...",
  "consent": true,
  "mode": "dryrun"
}
```
