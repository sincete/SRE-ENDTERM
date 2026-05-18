from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="Product Service")

REQUEST_COUNT = Counter("product_requests_total", "Total requests to product service")

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return {"status": "online", "service": "Product Service"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/products")
def list_products():
    REQUEST_COUNT.inc()
    return {"products": ["item-1", "item-2", "item-3"]}

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)