FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 9000

CMD ["sh", "-c", "exec uvicorn api:app --host 0.0.0.0 --port ${APP_PORT:-9000}"]