from datetime import datetime, timezone
from typing import Counter

from flask import Flask, jsonify, request
import prometheus_client

app = Flask(__name__)
log_attempts = prometheus_client.Counter("log_attempts", "Number of log attempts", ["found"])

@app.post("/log")
def log_attempt():
    
    data = request.get_json(silent=True) or {}
    # Tylko metadane próby - usługa log nie dostaje pełnego skrótu, hasła ani dostępu do bazy
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "hash_prefix": str(data.get("hash_prefix", ""))[:5],
        "found": bool(data.get("found")),
    }
    log_attempts.labels(found=entry["found"]).inc()
    print(f"log: {entry}", flush=True)
    return jsonify({"status": "logged"}), 201

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.get("/metrics")
def metrics():
    return prometheus_client.generate_latest(prometheus_client.REGISTRY), 200, {"Content-Type": prometheus_client.CONTENT_TYPE_LATEST}