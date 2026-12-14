
import pandas as pd
from flask import Blueprint, jsonify

from src.database.connection import get_db_connection
from src.analysis.executive import get_executive_kpis


executive_bp = Blueprint("executive", __name__)


@executive_bp.route("/kpis")
def get_executive_overview():

    connection = None

    try:
        connection = get_db_connection()

        orders = pd.read_sql_query(
            "SELECT order_id, customer_id FROM orders",
            connection
        )

        order_details = pd.read_sql_query(
            """
            SELECT unit_price, quantity, discount
            FROM order_details
            """,
            connection
        )

        products = pd.read_sql_query(
            "SELECT product_id FROM products",
            connection
        )

        customers = pd.read_sql_query(
            "SELECT customer_id FROM customers",
            connection
        )

        employees = pd.read_sql_query(
            "SELECT employee_id FROM employees",
            connection
        )

        categories = pd.read_sql_query(
            "SELECT category_id FROM categories",
            connection
        )

        suppliers = pd.read_sql_query(
            "SELECT supplier_id FROM suppliers",
            connection
        )

        kpis = get_executive_kpis(
            orders=orders,
            order_details=order_details,
            products=products,
            customers=customers,
            employees=employees,
            categories=categories,
            suppliers=suppliers
        )

        return jsonify(kpis)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
