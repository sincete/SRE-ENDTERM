from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="Auth Service")

REQUEST_COUNT = Counter("auth_requests_total", "Total requests to auth service")
ERROR_COUNT   = Counter("auth_errors_total",   "Total errors in auth service")

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return {"status": "online", "service": "Auth Service"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/login")
def login():
    REQUEST_COUNT.inc()
    return {"token": "mock-jwt-token", "status": "ok"}

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)