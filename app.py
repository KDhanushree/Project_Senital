from flask import Flask, jsonify, render_template
from datetime import datetime
import psutil
import os
import platform

app = Flask(__name__)

# Project Sentinel System Data
system = {
    "total_systems": 24,
    "active_systems": 21,
    "cpu": 0,
    "ram": 0,
    "disk": 0,
    "response_time": 0,
    "availability": 99.9,
    "system_health": 100,
    "status": "Healthy",
    "incident": None,
    "alerts": [],
    "history": []
}

# Add activity history
def add_history(message):
    system["history"].insert(0, {
        "message": message,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    system["history"] = system["history"][:50]


# Read actual server metrics
def collect_metrics():
    try:
        system["cpu"] = psutil.cpu_percent(interval=0.2)
        system["ram"] = psutil.virtual_memory().percent
        system["disk"] = psutil.disk_usage("/").percent

        system["alerts"] = []

        if system["cpu"] > 80:
            system["alerts"].append("High CPU Usage")

        if system["ram"] > 80:
            system["alerts"].append("High RAM Usage")

        if system["disk"] > 90:
            system["alerts"].append("High Disk Usage")

        if system["alerts"]:
            system["status"] = "Warning"
            system["system_health"] = 75
        elif system["incident"]:
            system["status"] = "Degraded"
        else:
            system["status"] = "Healthy"
            system["system_health"] = 100

    except Exception as error:
        system["status"] = "Monitoring Error"
        system["alerts"] = ["Unable to collect system metrics"]
        print("Monitoring Error:", error)


# Home Dashboard
@app.route("/")
def home():
    return render_template("index.html")


# Live System Status
@app.route("/api/status")
def status():
    collect_metrics()
    return jsonify(system)


# Simulate an incident for demonstration
@app.route("/api/simulate")
def simulate():
    system["incident"] = {
        "type": "High Resource Usage",
        "description": "Simulated system performance issue",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    system["status"] = "Degraded"
    system["system_health"] = 45

    add_history("Demo incident detected")

    return jsonify({
        "success": True,
        "message": "Demo incident created",
        "incident": system["incident"]
    })


# Root Cause Analysis (Rule-based demo)
@app.route("/api/analyze")
def analyze():
    if not system["incident"]:
        return jsonify({
            "success": False,
            "message": "No active incident to analyze"
        })

    causes = []

    if system["cpu"] > 80:
        causes.append("High CPU utilization")

    if system["ram"] > 80:
        causes.append("High RAM utilization")

    if system["disk"] > 90:
        causes.append("High disk utilization")

    if not causes:
        causes.append("Simulated performance incident")

    explanation = "Possible causes: " + ", ".join(causes)

    add_history("Root cause analysis completed")

    return jsonify({
        "success": True,
        "analysis": explanation,
        "type": "Rule-based analysis"
    })


# Recovery Demonstration
@app.route("/api/recover")
def recover():
    if not system["incident"]:
        return jsonify({
            "success": False,
            "message": "No active incident"
        })

    system["incident"] = None
    system["status"] = "Recovery Demo Completed"
    system["system_health"] = 100

    add_history("Recovery demonstration completed")

    return jsonify({
        "success": True,
        "message": "Recovery demonstration completed. No actual server configuration was changed."
    })


# Verify Recovery
@app.route("/api/verify")
def verify():
    collect_metrics()

    if system["incident"]:
        result = False
        message = "An active incident remains"
    elif system["alerts"]:
        result = False
        message = "Resource threshold alerts are still active"
    else:
        result = True
        message = "System is currently within configured thresholds"

    add_history("Recovery verification performed")

    return jsonify({
        "success": result,
        "message": message,
        "status": system["status"],
        "cpu": system["cpu"],
        "ram": system["ram"],
        "disk": system["disk"]
    })


# Activity History
@app.route("/api/history")
def history():
    return jsonify(system["history"])


# Server Information
@app.route("/api/info")
def info():
    return jsonify({
        "platform": platform.system(),
        "processor": platform.processor(),
        "python_version": platform.python_version(),
        "hostname": platform.node()
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)