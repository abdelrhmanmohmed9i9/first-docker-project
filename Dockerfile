FROM ubuntu:22.04

LABEL maintainer="you@example.com"
LABEL description="Flask visit counter app"

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
   python3 \
   python3-pip \
   && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY app/requirements.txt .

RUN pip3 install --no-cache-dir -r requirements.txt

COPY app/ .

EXPOSE 5000

ENV REDIS_HOST=redis

CMD ["python3", "app.py"]
