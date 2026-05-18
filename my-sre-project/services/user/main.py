from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="User Service")

REQUEST_COUNT = Counter("user_requests_total", "Total requests to user service")

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return {"status": "online", "service": "User Service"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/users")
def list_users():
    REQUEST_COUNT.inc()
    return {"users": ["user-1", "user-2"]}

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)