
import pandas as pd
import numpy as np
from flask import Blueprint, jsonify

from src.database.connection import get_db_connection
from src.analysis.suppliers import (
    get_supplier_kpis,
    get_top_suppliers_by_revenue,
    get_supplier_revenue_quantity,
    get_products_per_supplier,
    get_supplier_inventory_status,
    get_supplier_stock_alerts
)
suppliers_bp = Blueprint("suppliers", __name__)


@suppliers_bp.route("/kpis")
def get_suppliers_overview():
    connection = None

    try:
        connection = get_db_connection()

        suppliers = pd.read_sql_query(
            """
            SELECT supplier_id
            FROM suppliers
            """,
            connection
        )

        products = pd.read_sql_query(
            """
            SELECT
                product_id,
                units_in_stock,
                units_on_order,
                reorder_level
            FROM products
            """,
            connection
        )

        products["needs_reorder"] = (
            products["units_in_stock"] <= products["reorder_level"]
        )

        products["stock_status"] = np.select(
            [
                products["units_in_stock"] == 0,
                products["needs_reorder"]
            ],
            ["Out of Stock", "Needs Reorder"],
            default="Sufficient Stock"
        )

        kpis = get_supplier_kpis(
            suppliers=suppliers,
            products=products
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

@suppliers_bp.route("/top-by-revenue")
def get_top_suppliers_revenue():
    connection = None

    try:
        connection = get_db_connection()

        sales_details = pd.read_sql_query(
            """
            SELECT
                s.company_name,
                od.product_id,
                od.unit_price,
                od.quantity,
                od.discount
            FROM order_details od
            JOIN products p
                ON od.product_id = p.product_id
            JOIN suppliers s
                ON p.supplier_id = s.supplier_id
            """,
            connection
        )

        result = get_top_suppliers_by_revenue(sales_details)

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@suppliers_bp.route("/revenue-quantity")
def get_suppliers_revenue_quantity():
    connection = None

    try:
        connection = get_db_connection()

        sales_details = pd.read_sql_query(
            """
            SELECT
                s.company_name,
                od.unit_price,
                od.quantity,
                od.discount
            FROM order_details od
            JOIN products p
                ON od.product_id = p.product_id
            JOIN suppliers s
                ON p.supplier_id = s.supplier_id
            """,
            connection
        )

        result = get_supplier_revenue_quantity(sales_details)

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@suppliers_bp.route("/products-per-supplier")
def suppliers_products_count():
    connection = None

    try:
        connection = get_db_connection()

        supplier_products = pd.read_sql_query(
            """
            SELECT
                s.company_name,
                p.product_id
            FROM suppliers s
            LEFT JOIN products p
                ON s.supplier_id = p.supplier_id
            """,
            connection
        )

        result = get_products_per_supplier(supplier_products)

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@suppliers_bp.route("/inventory-status")
def suppliers_inventory_status():
    connection = None

    try:
        connection = get_db_connection()

        supplier_products = pd.read_sql_query(
            """
            SELECT
                s.company_name,
                p.product_id,
                p.units_in_stock,
                p.units_on_order,
                p.reorder_level
            FROM suppliers s
            LEFT JOIN products p
                ON s.supplier_id = p.supplier_id
            """,
            connection
        )

        supplier_products["needs_reorder"] = (
            supplier_products["units_in_stock"]
            <= supplier_products["reorder_level"]
        )

        supplier_products["stock_status"] = np.select(
            [
                supplier_products["units_in_stock"] == 0,
                supplier_products["needs_reorder"]
            ],
            ["Out of Stock", "Needs Reorder"],
            default="Sufficient Stock"
        )

        result = get_supplier_inventory_status(
            supplier_products
        )

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@suppliers_bp.route("/stock-alerts")
def suppliers_stock_alerts():
    connection = None

    try:
        connection = get_db_connection()

        supplier_products = pd.read_sql_query(
            """
            SELECT
                s.company_name,
                p.product_id,
                p.product_name,
                p.units_in_stock,
                p.units_on_order,
                p.reorder_level
            FROM suppliers s
            JOIN products p
                ON s.supplier_id = p.supplier_id
            """,
            connection
        )

        supplier_products["needs_reorder"] = (
            supplier_products["units_in_stock"]
            <= supplier_products["reorder_level"]
        )

        supplier_products["stock_status"] = np.select(
            [
                supplier_products["units_in_stock"] == 0,
                supplier_products["needs_reorder"]
            ],
            ["Out of Stock", "Needs Reorder"],
            default="Sufficient Stock"
        )

        result = get_supplier_stock_alerts(
            supplier_products
        )

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
