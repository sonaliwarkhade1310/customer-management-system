
from flask import Flask, jsonify, request
from database import Database

app = Flask(__name__)

db = Database()

# HOME API
@app.route("/")
def home():
    return "Customer Management System API is Running!"


# ADD CUSTOMER API
@app.route("/add_customer", methods=["POST"])
def add_customer():

    data = request.get_json()

    name = data.get("name")
    mobile = data.get("mobile")
    city = data.get("city")

    try:
        db.add_customer(name, mobile, city)

        return jsonify({
            "message": "Customer Added Successfully!"
        }), 201

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 400


# GET ALL CUSTOMERS API
@app.route("/customers", methods=["GET"])
def get_customers():

    db.cursor.execute("SELECT * FROM customers")
    records = db.cursor.fetchall()

    customers = []

    for record in records:
        customer = {
            "id": record[0],
            "name": record[1],
            "mobile": record[2],
            "city": record[3]
        }

        customers.append(customer)

    return jsonify(customers)


# SEARCH CUSTOMER API
@app.route("/search_customer/<mobile>", methods=["GET"])
def search_customer(mobile):

    db.cursor.execute(
        "SELECT * FROM customers WHERE mobile = ?",
        (mobile,)
    )

    record = db.cursor.fetchone()

    if record:
        customer = {
            "id": record[0],
            "name": record[1],
            "mobile": record[2],
            "city": record[3]
        }

        return jsonify(customer)

    else:
        return jsonify({
            "message": "Customer Not Found!"
        }), 404


# UPDATE CUSTOMER API
@app.route("/update_customer/<mobile>", methods=["PUT"])
def update_customer(mobile):

    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON data required!"}), 400

    new_mobile = data.get("new_mobile")
    new_city = data.get("new_city")

    if not new_mobile or not new_city:
        return jsonify({"error": "Mobile and City required!"}), 400

    db.cursor.execute("""
    UPDATE customers
    SET mobile = ?, city = ?
    WHERE mobile = ?
    """, (new_mobile, new_city, mobile))

    db.conn.commit()

    if db.cursor.rowcount > 0:
        return jsonify({
            "message": "Customer Updated Successfully!"
        })

    else:
        return jsonify({
            "message": "Customer Not Found!"
        }), 404


if __name__ == "__main__":
    app.run(debug=True)
