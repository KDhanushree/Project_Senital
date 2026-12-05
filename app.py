from flask import Flask, jsonify, render_template
from datetime import datetime
import psutil
app = Flask(__name__)

# System Monitoring Data
system = {
    "total_systems": 24,
    "active_systems": 21,
    "cpu": 32,
    "response_time": 180,
    "availability": 99.9,
    "system_health": 98,
    "status": "Healthy",
    "incident": None,
    "history": [
        {
            "time": datetime.now().strftime("%H:%M:%S"),
            "event": "System initialized successfully"
        }
    ]
}


# Dashboard Home
@app.route("/")
def home():
    return render_template("index.html")


# System Status API
@app.route("/api/status")
def status():
    system["cpu"]=psutil.cpu_percent(interval=1)
    system["ram"]=psutil.virtual_memory().percent
    system["disk"]= psutil.disk_usage('/').percent
    return jsonify(system)
# Simulate System Failure (Demo)
@app.route("/api/simulate")
def simulate():

    system["cpu"] = 95
    system["response_time"] = 1800
    system["availability"] = 92.5
    system["system_health"] = 45
    system["status"] = "Degraded"

    system["incident"] = {
        "severity": "Critical",
        "title": "High CPU Usage",
        "cause": None
    }

    system["history"].append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "event": "Demo failure detected"
    })

    return jsonify(system)


# AI Root Cause Analysis (Rule-based Demo)
@app.route("/api/analyze")
def analyze():

    if system["incident"] is None:
        return jsonify({
            "message": "No incident found"
        })

    system["incident"]["cause"] = (
        "Excessive resource consumption "
        "is causing increased response time."
    )

    system["history"].append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "event": "Root cause analysis completed"
    })

    return jsonify(system)


# Controlled Demo Recovery
@app.route("/api/recover")
def recover():

    if not system["incident"] or not system["incident"]["cause"]:
        return jsonify({
            "message": "Analyze incident first"
        }), 400

    system["cpu"] = 25
    system["response_time"] = 150
    system["availability"] = 99.95
    system["system_health"] = 99
    system["status"] = "Healthy"

    system["history"].append({
        "time": datetime.now().strftime("%H:%M:%S"),
        "event": "Demo recovery completed"
    })

    return jsonify(system)


# Recovery Verification
@app.route("/api/verify")
def verify():

    healthy = (
        system["cpu"] < 80
        and system["response_time"] < 1000
    )

    if healthy:
        system["incident"] = None

    return jsonify({
        "verified": healthy,
        "message": (
            "Recovery successful"
            if healthy
            else "Recovery unsuccessful"
        ),
        "system": system
    })


# Incident History API
@app.route("/api/history")
def history():

    return jsonify(system["history"])


# Run Flask Server
if __name__ == "__main__":
    app.run(debug=True)