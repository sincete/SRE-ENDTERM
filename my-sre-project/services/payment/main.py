from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, Gauge, generate_latest, CONTENT_TYPE_LATEST
import random

app = FastAPI(title="Payment Service")

REQUEST_COUNT  = Counter("payment_requests_total",  "Total requests to payment service")
ERROR_COUNT    = Counter("payment_errors_total",    "Total errors in payment service")
SUCCESS_COUNT  = Counter("payment_success_total",   "Successful payments processed")
PENDING_GAUGE  = Gauge("payment_pending_total",     "Currently pending payments")

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return {"status": "online", "service": "Payment Service"}

@app.get("/health")
def health():
    return {"status": "healthy", "service": "Payment Service"}

@app.post("/pay")
def process_payment():
    REQUEST_COUNT.inc()
    PENDING_GAUGE.inc()
    success = random.random() > 0.1 
    PENDING_GAUGE.dec()
    if success:
        SUCCESS_COUNT.inc()
        return {"status": "success", "transaction_id": f"TXN-{random.randint(10000,99999)}"}
    else:
        ERROR_COUNT.inc()
        return {"status": "failed", "reason": "insufficient funds"}

@app.get("/pay")
def payment_status():
    REQUEST_COUNT.inc()
    return {"status": "payment service online", "success_rate": "90%"}

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)