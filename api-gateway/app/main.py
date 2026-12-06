from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

USER_SERVICE_URL = os.getenv(
    "USER_SERVICE_URL",
    "http://localhost:5001"
)

ORDER_SERVICE_URL = os.getenv(
    "ORDER_SERVICE_URL",
    "http://localhost:5002"
)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "api-gateway"
    })


def forward_request(target_url):
    try:
        response = requests.get(target_url, timeout=5)

        return (
            response.content,
            response.status_code,
            {
                "Content-Type": response.headers.get(
                    "Content-Type",
                    "application/json"
                )
            }
        )

    except requests.exceptions.RequestException:
        return jsonify({
            "error": "Bad Gateway",
            "message": "Downstream service is unavailable"
        }), 502


@app.route("/api/users", defaults={"path": ""}, methods=["GET"])
@app.route("/api/users/<path:path>", methods=["GET"])
def proxy_users(path):
    target_url = f"{USER_SERVICE_URL}/users"

    if path:
        target_url += f"/{path}"

    return forward_request(target_url)


@app.route("/api/orders", defaults={"path": ""}, methods=["GET"])
@app.route("/api/orders/<path:path>", methods=["GET"])
def proxy_orders(path):
    target_url = f"{ORDER_SERVICE_URL}/orders"

    if path:
        target_url += f"/{path}"

    return forward_request(target_url)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)