# Multi-Container Web Stack (Nginx + Flask API)

A two-tier containerized application orchestrated with Docker Compose and YAML.

## Architecture
Client (Port 8080) -> Nginx Reverse Proxy (Port 80) -> Internal Bridge Network -> Flask API (Port 5000, non-root)

## How to Run
    docker compose up -d --build
    curl http://localhost:8080

## Verification & Troubleshooting
- Check running containers: docker compose ps
- View logs: docker compose logs -f
- Clean teardown: docker compose down
