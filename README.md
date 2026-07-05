# gym-progress-api
A simple FastAPI REST API for tracking gym lifts and personal progress.

## Endpoints

- `GET /health`
- `POST /lifts`
- `GET /lifts`
- `GET /lifts/{exercise}`
- `DELETE /lifts/{id}`

## Run locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload

# Health check:
curl http://localhost:8000/health

# Create a lift:
curl -X POST http://localhost:8000/lifts \
-H "Content-Type: application/json" \
-d '{"exercise": "leg_press", "weight": 130, "reps": 10}'

# Get all lifts:
curl http://localhost:8000/lifts

# Delete a lift:
curl -X DELETE http://localhost:8000/lifts/1 
```

## Run with Docker

```bash
docker build -t gym-progress-api .
docker run -p 8000:8000 gym-progress-api