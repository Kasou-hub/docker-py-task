# Python Docker Tasks API

Simple FastAPI task API containerized with Docker.

## Tech Stack
- **Python** 3.12
- **FastAPI**
- **Uvicorn**
- **Docker**

## Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/tasks` | Get all tasks |
| POST | `/tasks` | Create new task |

## POST body paradeigma
```json
{
  "title": "Ma8e Docker!!!!!"
}
```

## Local Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open: [http://localhost:8000/docs](http://localhost:8000/docs)

## Docker Run

```bash
docker build -t task-api .
docker run -p 8001:8000 task-api
```

Open: [http://localhost:8001/docs](http://localhost:8001/docs)

## Skopos
Ena mini project gia na fanoun basikes 
gnwseis se python & Docker!