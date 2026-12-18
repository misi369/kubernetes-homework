import os
import socket as sc
import time
from concurrent.futures import ThreadPoolExecutor

import requests
import flask
from flask import jsonify


app = flask.Flask("flask")
@app.route("/api/message")
def message():
    return jsonify({
                    "message": "Hello from Python! Edited python",
                    "application": "Kubernetes homework",
                    })

@app.route("/api/info")
def info():
    return jsonify({
        "hostname": sc.gethostname(),
        "version": "1.0",
    })


@app.route("/api/compute")
def compute():
    seconds = float(flask.request.args.get("seconds", 5))
    if seconds > 15:
        seconds = 15

    start = time.time()
    n = 0
    while time.time() - start < seconds:
        for i in range(5000):
            n = n + i*i
    end = round(time.time() - start, 2)

    return jsonify({
        "hostname": sc.gethostname(),
        "execution_time": end,
        "calculation": "square sum",
        "result": n,
    })

@app.route("/health")
def health():
    return jsonify({"state":"Ok"}), 200


def run_load_generator():
    url = os.environ.get("BACKEND_URL", "http://python-backend:8347") + "/api/compute"
    interval = float(os.environ.get("REQUEST_INTERVAL", "2"))
    duration = float(os.environ.get("COMPUTE_DURATION", "5"))
    workers = int(os.environ.get("CONCURRENT_REQUESTS", "3"))

    def send(_):
        try:
            r = requests.get(url, params={"seconds": duration}, timeout=60)
            print(r.status_code, r.text[:120], flush=True)
        except Exception as e:
            print("Error:", e, flush=True)

    with ThreadPoolExecutor(max_workers=workers) as ex:
        while True:
            list(ex.map(send, range(workers)))
            time.sleep(interval)

if __name__ == "__main__":
    mode = os.environ.get("APP_MODE")
    if(mode is None):
        mode ="server"

    if mode == "server":
        app.run(host="0.0.0.0", port=5000)
    elif mode == "load-generator":
        run_load_generator()
