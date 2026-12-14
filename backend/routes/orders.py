
from flask import Blueprint, jsonify
from src.database.connection import get_db_connection

orders_bp = Blueprint("orders", __name__)


@orders_bp.route("/count")
def get_orders_count():

    connection = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM orders")
        total_orders = cursor.fetchone()[0]

        cursor.close()

        return jsonify({
            "total_orders": total_orders
        })

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
