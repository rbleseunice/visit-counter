# Visit Counter

A simple multi-container app that counts page visits using Redis, built to practice Docker Compose.

## What it demonstrates
- Multi-container orchestration with Docker Compose
- Service-to-service networking (`app` connects to `redis` via service name)
- Connection retry logic for container startup timing
- RDB snapshot persistence across restarts (until volumes/data are removed)

## How to run
```bash
docker compose up --build

