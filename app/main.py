import os
import psutil
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

app = FastAPI(title="Sentinel Cloud Health & Task Monitor", version="1.0.0")

# Prometheus custom metric to count requests
REQUEST_COUNT = Counter("sentinel_requests_total", "Total HTTP requests", ["endpoint"])

# In-memory store for deployment/maintenance tasks
tasks = [
    {"id": 1, "title": "Configure Terraform S3 backend", "status": "completed"}
]


class TaskCreate(BaseModel):
    title: str
    status: str = "pending"


@app.get("/")
def read_root():
    REQUEST_COUNT.labels(endpoint="/").inc()
    return {
        "service": "Sentinel API",
        "version": "1.0.0",
        "environment": os.getenv("APP_ENV", "development"),
    }


@app.get("/health")
def health_check():
    REQUEST_COUNT.labels(endpoint="/health").inc()
    return {"status": "healthy"}


@app.get("/system-stats")
def system_stats():
    REQUEST_COUNT.labels(endpoint="/system-stats").inc()
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    return {
        "cpu_percent": psutil.cpu_percent(interval=0.2),
        "memory_used_percent": memory.percent,
        "disk_used_percent": disk.percent,
    }


@app.get("/tasks")
def get_tasks():
    REQUEST_COUNT.labels(endpoint="/tasks").inc()
    return {"tasks": tasks}


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    REQUEST_COUNT.labels(endpoint="/tasks").inc()
    if not task.title.strip():
        raise HTTPException(status_code=400, detail="Task title cannot be empty")
    new_task = {"id": len(tasks) + 1, "title": task.title, "status": task.status}
    tasks.append(new_task)
    return new_task


@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)