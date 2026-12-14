
import pandas as pd
import numpy as np
from flask import Blueprint, jsonify

from src.database.connection import get_db_connection
from src.analysis.suppliers import get_supplier_kpis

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
