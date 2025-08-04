from flask import Flask, render_template, request
from prometheus_client import Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import random

app = Flask(__name__)

# Prometheus metrics
VISIT_COUNTER = Counter("page_visits", "Total visits to landing page")
CLICK_COUNTER = Counter("button_clicks", "Number of times CTA button clicked")
ACTIVE_USERS = Gauge("active_users", "Current number of active users (simulated)")
REQUEST_LATENCY = Histogram("request_latency_seconds", "Request latency for landing page")

@app.route("/")
def index():
    start = time.time()
    VISIT_COUNTER.inc()  # Increase visit count

    # Simulate active users
    active = random.randint(1, 20)
    ACTIVE_USERS.set(active)

    latency = time.time() - start
    REQUEST_LATENCY.observe(latency)

    return render_template(
        "index.html",
        visits=VISIT_COUNTER._value.get(),
        clicks=CLICK_COUNTER._value.get(),
        active_users=ACTIVE_USERS._value.get(),
        latency=latency
    )

@app.route("/cta-click", methods=["POST"])
def cta_click():
    CLICK_COUNTER.inc()
    return "CTA Click registered!", 200

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(debug=True)
