"""Local-only Flask dashboard; servers and CPU are simulated."""
import math
import pickle

from flask import Flask, render_template, request
from train_model import MODEL_PATH

app = Flask(__name__)
CAPACITY_PER_SERVER = 100  # Requests per minute per simulated server.
MAX_REQUESTS = 1_000_000


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Model missing. Run: python train_model.py")
    # Load only our own file: pickle files from strangers can run malicious code.
    with MODEL_PATH.open("rb") as file:
        return pickle.load(file)


def calculate_scaling(current_requests, model):
    if not isinstance(current_requests, int) or isinstance(current_requests, bool):
        raise ValueError("Requests must be a whole number.")
    if not 0 <= current_requests <= MAX_REQUESTS:
        raise ValueError("Enter a whole number from 0 to 1,000,000.")
    prediction = float(model.predict([[current_requests]])[0])
    predicted_requests = max(0, int(round(prediction)))
    active_servers = max(1, math.ceil(predicted_requests / CAPACITY_PER_SERVER))
    total_capacity = active_servers * CAPACITY_PER_SERVER
    cpu_usage = round(min(100, current_requests / total_capacity * 100), 1)
    return {
        "current": current_requests,
        "predicted": predicted_requests,
        "servers": active_servers,
        "cpu": cpu_usage,
        "capacity": total_capacity,
        "headroom": total_capacity - predicted_requests,
    }


@app.route("/", methods=["GET", "POST"])
def dashboard():
    error = None
    entered = "0"
    metrics = None
    try:
        model = load_model()
    except (FileNotFoundError, pickle.UnpicklingError, EOFError, AttributeError, ImportError, ValueError):
        return render_template("index.html", metrics=None, error="Model unavailable. Stop the app, run python train_model.py, then restart it.", entered=entered), 503
    if request.method == "POST":
        entered = request.form.get("requests", "").strip()
        try:
            if not entered.isascii() or not entered.isdecimal():
                raise ValueError("Enter a whole number from 0 to 1,000,000.")
            metrics = calculate_scaling(int(entered), model)
        except ValueError as problem:
            error = str(problem)
    else:
        metrics = calculate_scaling(0, model)
    return render_template("index.html", metrics=metrics, error=error, entered=entered), 400 if error else 200


if __name__ == "__main__":
    # Loopback only: this is a local college project, not a production service.
    app.run(host="127.0.0.1", port=5000, debug=False)
