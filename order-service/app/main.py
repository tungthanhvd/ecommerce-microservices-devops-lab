from flask import Flask, jsonify

app = Flask(__name__)

# Dữ liệu đơn hàng mẫu
orders = [
    {
        "id": 1,
        "user_id": 1,
        "product": "Laptop Dell",
        "quantity": 1,
        "total": 15000000,
        "status": "confirmed"
    },
    {
        "id": 2,
        "user_id": 2,
        "product": "Mouse Logitech",
        "quantity": 2,
        "total": 1000000,
        "status": "pending"
    }
]


# Kiểm tra trạng thái service
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "order-service"
    })


# Lấy danh sách đơn hàng
@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)


# Lấy thông tin một đơn hàng theo ID
@app.route("/orders/<int:order_id>", methods=["GET"])
def get_order(order_id):
    order = next(
        (o for o in orders if o["id"] == order_id),
        None
    )

    if order is None:
        return jsonify({"error": "Order not found"}), 404

    return jsonify(order)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=False)