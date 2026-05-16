# 🐳 Docker Visit Counter

A professional Flask + Redis visit counter app built with Docker.

## Tech Stack
- **Flask** — Python web framework
- **Redis** — In-memory data store
- **Docker** — Containerization
- **Docker Networking** — Container communication
- **Docker Volumes** — Data persistence

## Project Structure

my-docker-app/
├── app/
│   ├── app.py
│   └── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md

## How to Run

### 1. Create network and volume
```bash
docker network create my-app-network
docker volume create redis-data
```

### 2. Run Redis
```bash
docker run -d \
  --name redis \
  --network my-app-network \
  -v redis-data:/data \
  redis:alpine
```

### 3. Build and run Flask
```bash
docker build -t flask-app .

docker run -d \
  --name flask-app \
  --network my-app-network \
  -p 5000:5000 \
  -e REDIS_HOST=redis \
  flask-app
```

### 4. Visit the app
Open your browser at `http://localhost:5000`
EOF
