import logging
import os
import threading
import time

from flask import Flask, g, jsonify, render_template, request

from blood_pressure import BloodPressure

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

_metrics_lock = threading.Lock()
_metrics = {
    "request_count": 0,
    "calculation_count": 0,
    "categories": {"low": 0, "ideal": 0, "pre_high": 0, "high": 0},
}

_CATEGORY_KEY_MAP = {
    "Low Blood Pressure": "low",
    "Ideal Blood Pressure": "ideal",
    "Pre-High Blood Pressure": "pre_high",
    "High Blood Pressure": "high",
}


@app.before_request
def before_request():
    g.start_time = time.time()
    with _metrics_lock:
        _metrics["request_count"] += 1


@app.after_request
def after_request(response):
    duration = time.time() - g.get("start_time", time.time())
    logger.info("%s %s %d %.3fs", request.method, request.path, response.status_code, duration)
    return response


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    errors = []
    systolic = 120
    diastolic = 80

    if request.method == "POST":
        try:
            systolic = int(request.form.get("systolic", 0))
            diastolic = int(request.form.get("diastolic", 0))

            if not (BloodPressure.SYSTOLIC_MIN <= systolic <= BloodPressure.SYSTOLIC_MAX):
                errors.append(
                    f"Systolic must be between {BloodPressure.SYSTOLIC_MIN} and {BloodPressure.SYSTOLIC_MAX}"
                )
            if not (BloodPressure.DIASTOLIC_MIN <= diastolic <= BloodPressure.DIASTOLIC_MAX):
                errors.append(
                    f"Diastolic must be between {BloodPressure.DIASTOLIC_MIN} and {BloodPressure.DIASTOLIC_MAX}"
                )
            if systolic <= diastolic:
                errors.append("Systolic must be greater than Diastolic")

            if not errors:
                result = BloodPressure(systolic=systolic, diastolic=diastolic)
                key = _CATEGORY_KEY_MAP.get(result.category.value)
                with _metrics_lock:
                    _metrics["calculation_count"] += 1
                    if key:
                        _metrics["categories"][key] += 1
                logger.info(
                    "BP reading %d/%d classified as %s",
                    systolic,
                    diastolic,
                    result.category.value,
                )

        except ValueError:
            errors.append("Please enter valid numbers")

    return render_template(
        "index.html", result=result, errors=errors, systolic=systolic, diastolic=diastolic
    )


@app.route("/health")
def health():
    return jsonify({"status": "ok", "slot": os.environ.get("SLOT", "blue")})


@app.route("/metrics")
def metrics():
    with _metrics_lock:
        return jsonify(dict(_metrics))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
