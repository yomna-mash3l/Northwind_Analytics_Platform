
import pandas as pd
from flask import Blueprint, jsonify

from src.database.connection import get_db_connection
from src.analysis.operations import (
    get_operations_kpis,
    get_monthly_shipping_performance,
    get_shipping_company_performance,
    get_preparation_time_distribution
)

operations_bp = Blueprint("operations", __name__)


@operations_bp.route("/kpis")
def get_operations_overview():
    connection = None

    try:
        connection = get_db_connection()

        orders = pd.read_sql_query(
            """
            SELECT
                order_id,
                order_date,
                required_date,
                shipped_date
            FROM orders
            """,
            connection
        )

        orders["order_date"] = pd.to_datetime(orders["order_date"])
        orders["required_date"] = pd.to_datetime(orders["required_date"])
        orders["shipped_date"] = pd.to_datetime(orders["shipped_date"])

        orders["preparation_days"] = (
            orders["shipped_date"] - orders["order_date"]
        ).dt.days

        orders["shipping_delay_days"] = (
            orders["shipped_date"] - orders["required_date"]
        ).dt.days

        orders["is_late"] = (
            orders["shipping_delay_days"] > 0
        ).astype("boolean")

        orders.loc[
            orders["shipped_date"].isna(), "is_late"
        ] = pd.NA

        kpis = get_operations_kpis(orders=orders)

        return jsonify(kpis)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
@operations_bp.route("/monthly-shipping-performance")
def get_monthly_shipping():
    connection = None

    try:
        connection = get_db_connection()

        orders = pd.read_sql_query(
            """
            SELECT
                order_id,
                order_date,
                required_date,
                shipped_date
            FROM orders
            """,
            connection
        )

        orders["order_date"] = pd.to_datetime(orders["order_date"])
        orders["required_date"] = pd.to_datetime(orders["required_date"])
        orders["shipped_date"] = pd.to_datetime(orders["shipped_date"])

        orders["shipping_delay_days"] = (
            orders["shipped_date"] - orders["required_date"]
        ).dt.days

        orders["is_late"] = (
            orders["shipping_delay_days"] > 0
        ).astype("boolean")

        orders.loc[
            orders["shipped_date"].isna(), "is_late"
        ] = pd.NA

        result = get_monthly_shipping_performance(orders)

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
@operations_bp.route("/shipping-company-performance")
def get_shipping_companies():
    connection = None

    try:
        connection = get_db_connection()

        orders = pd.read_sql_query(
            """
            SELECT
                o.order_id,
                o.order_date,
                o.required_date,
                o.shipped_date,
                s.company_name AS shipper_name
            FROM orders o
            LEFT JOIN shippers s
                ON o.ship_via = s.shipper_id
            """,
            connection
        )

        orders["order_date"] = pd.to_datetime(orders["order_date"])
        orders["required_date"] = pd.to_datetime(orders["required_date"])
        orders["shipped_date"] = pd.to_datetime(orders["shipped_date"])

        orders["preparation_days"] = (
            orders["shipped_date"] - orders["order_date"]
        ).dt.days

        orders["shipping_delay_days"] = (
            orders["shipped_date"] - orders["required_date"]
        ).dt.days

        orders["is_late"] = (
            orders["shipping_delay_days"] > 0
        ).astype("boolean")

        orders.loc[
            orders["shipped_date"].isna(), "is_late"
        ] = pd.NA

        result = get_shipping_company_performance(orders)

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@operations_bp.route("/preparation-time-distribution")
def get_preparation_distribution():
    connection = None

    try:
        connection = get_db_connection()

        orders = pd.read_sql_query(
            """
            SELECT
                order_id,
                order_date,
                shipped_date
            FROM orders
            """,
            connection
        )

        orders["order_date"] = pd.to_datetime(orders["order_date"])
        orders["shipped_date"] = pd.to_datetime(orders["shipped_date"])

        orders["preparation_days"] = (
            orders["shipped_date"] - orders["order_date"]
        ).dt.days

        result = get_preparation_time_distribution(orders)

        return jsonify(result)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()