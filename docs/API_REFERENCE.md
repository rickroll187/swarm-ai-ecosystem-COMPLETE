# API Reference

## Endpoints

### GET /
Returns API information

### GET /health
Health check endpoint

### GET /projects
List all 75+ projects

### GET /projects/{category}
Get projects by category

### POST /predict
Make predictions

Request:
```json
{
  "text": "Sample text",
  "model": "text_classifier"
}
```

Response:
```json
{
  "prediction": "safe",
  "confidence": 0.95,
  "model": "text_classifier"
}
```

## Full API docs: http://localhost:8000/docs
