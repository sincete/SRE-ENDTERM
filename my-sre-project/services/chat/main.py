from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="Chat Service")

REQUEST_COUNT = Counter("chat_requests_total", "Total requests to chat service")

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return {"status": "online", "service": "Chat Service"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/messages")
def list_messages():
    REQUEST_COUNT.inc()
    return {"messages": []}

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)