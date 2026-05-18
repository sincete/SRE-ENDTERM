from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
import os
import psycopg2
from prometheus_client import Counter, Gauge, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(title="Order Service")

DB_NAME = os.getenv("DB_NAME", "sre_db")
DB_HOST = os.getenv("DB_HOST", "db")
DB_USER = os.getenv("DB_USER", "user")
DB_PASS = os.getenv("DB_PASS", "password")

REQUEST_COUNT = Counter("order_requests_total", "Total requests to order service")
ERROR_COUNT   = Counter("order_errors_total",   "Total errors in order service")
DB_STATUS     = Gauge("order_db_connected",      "DB connection status (1=up, 0=down)")

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return {"service": "Order", "status": "online"}

@app.get("/health")
def health():
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME, host=DB_HOST,
            user=DB_USER, password=DB_PASS,
            connect_timeout=3
        )
        conn.close()
        DB_STATUS.set(1)
        return {"status": "healthy", "db": "connected"}
    except Exception as e:
        DB_STATUS.set(0)
        ERROR_COUNT.inc()
        return {"status": "unhealthy", "db": "disconnected", "error": str(e)}

@app.get("/orders")
def list_orders():
    REQUEST_COUNT.inc()
    return {"orders": [], "service": "Order"}

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)