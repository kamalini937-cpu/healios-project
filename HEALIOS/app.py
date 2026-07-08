app.py
from flask import Flask, render_template, jsonify
from monitor import get_system_metrics
from anomaly import detect_anomaly
from self_healing import perform_healing

app = Flask(__name__)

@app.route("/")
def dashboard():
    return render_template("index.html")

@app.route("/api/status")
def status():
    metrics = get_system_metrics()

    anomaly = detect_anomaly(metrics)

    action = "System Healthy"

    if anomaly:
        action = perform_healing(metrics)

    response = {
        "cpu": metrics["cpu"],
        "memory": metrics["memory"],
        "disk": metrics["disk"],
        "status": "Critical" if anomaly else "Healthy",
        "action": action
    }

    return jsonify(response)

if __name__ == "__main__":
    app.run(debug=True)