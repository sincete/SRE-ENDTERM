from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from prometheus_client import Counter, Gauge, generate_latest, CONTENT_TYPE_LATEST
from datetime import datetime

app = FastAPI(title="Notification Service")

REQUEST_COUNT   = Counter("notification_requests_total",  "Total requests to notification service")
SENT_COUNT      = Counter("notification_sent_total",      "Total notifications sent")
ERROR_COUNT     = Counter("notification_errors_total",    "Total notification errors")
QUEUE_SIZE      = Gauge("notification_queue_size",        "Current notification queue size")

notifications_log = []

@app.get("/")
def read_root():
    REQUEST_COUNT.inc()
    return {"status": "online", "service": "Notification Service"}

@app.get("/health")
def health():
    return {"status": "healthy", "service": "Notification Service", "queue_size": len(notifications_log)}

@app.post("/notify")
def send_notification():
    REQUEST_COUNT.inc()
    QUEUE_SIZE.inc()
    notification = {
        "id": len(notifications_log) + 1,
        "timestamp": datetime.utcnow().isoformat(),
        "type": "email",
        "status": "sent"
    }
    notifications_log.append(notification)
    SENT_COUNT.inc()
    QUEUE_SIZE.dec()
    return {"status": "sent", "notification_id": notification["id"]}

@app.get("/notify")
def list_notifications():
    REQUEST_COUNT.inc()
    return {"notifications": notifications_log[-10:], "total": len(notifications_log)}

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    return PlainTextResponse(generate_latest(), media_type=CONTENT_TYPE_LATEST)