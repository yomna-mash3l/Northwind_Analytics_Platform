
import pandas as pd
from flask import Blueprint, jsonify

from src.database.connection import get_db_connection
from src.analysis.sales import get_sales_kpis


sales_bp = Blueprint("sales", __name__)


@sales_bp.route("/kpis")
def get_sales_overview():

    connection = None

    try:
        connection = get_db_connection()

        orders = pd.read_sql_query(
            """
            SELECT order_id, shipped_date
            FROM orders
            """,
            connection
        )

        order_details = pd.read_sql_query(
            """
            SELECT order_id, unit_price, quantity, discount
            FROM order_details
            """,
            connection
        )

        kpis = get_sales_kpis(
            orders=orders,
            order_details=order_details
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


@sales_bp.route("/monthly-revenue")
def get_monthly_revenue():
    connection = None

    try:
        connection = get_db_connection()

        monthly_revenue = pd.read_sql_query(
            """
                SELECT
                    TO_CHAR(DATE_TRUNC('month', o.order_date), 'YYYY-MM') AS month,
                    ROUND(
                        SUM(
                            od.unit_price * od.quantity * (1 - od.discount)
                        )::numeric,
                        2
                    ) AS total_revenue,
                    COUNT(DISTINCT o.order_id) AS total_orders
                FROM orders o
                JOIN order_details od
                    ON o.order_id = od.order_id
                GROUP BY DATE_TRUNC('month', o.order_date)
                ORDER BY DATE_TRUNC('month', o.order_date);
            """,
            connection
        )

        return jsonify(
            monthly_revenue.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()



@sales_bp.route("/category-revenue")
def get_category_revenue():
    connection = None

    try:
        connection = get_db_connection()

        category_revenue = pd.read_sql_query(
            """
            SELECT
                c.category_name,
                ROUND(
                    SUM(
                        od.unit_price * od.quantity * (1 - od.discount)
                    )::numeric,
                    2
                ) AS total_revenue,
                SUM(od.quantity) AS total_quantity,
                COUNT(DISTINCT o.order_id) AS total_orders,
                ROUND(
                    (
                        SUM(
                            od.unit_price * od.quantity * (1 - od.discount)
                        )
                        /
                        SUM(
                            SUM(
                                od.unit_price * od.quantity * (1 - od.discount)
                            )
                        ) OVER ()
                        * 100
                    )::numeric,
                    2
                ) AS revenue_percentage

            FROM order_details od

            JOIN products p
                ON od.product_id = p.product_id

            JOIN categories c
                ON p.category_id = c.category_id

            JOIN orders o
                ON od.order_id = o.order_id

            GROUP BY c.category_id, c.category_name

            ORDER BY total_revenue DESC
            """,
            connection
        )

        return jsonify(
            category_revenue.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()


@sales_bp.route("/country-revenue")
def get_country_revenue():
    connection = None

    try:
        connection = get_db_connection()

        country_revenue = pd.read_sql_query(
            """
            SELECT
                c.country,
                ROUND(
                    SUM(
                        od.unit_price * od.quantity * (1 - od.discount)
                    )::numeric,
                    2
                ) AS total_revenue,
                COUNT(DISTINCT o.order_id) AS total_orders,
                COUNT(DISTINCT o.customer_id) AS total_customers,
                ROUND(
                    (
                        SUM(
                            od.unit_price * od.quantity * (1 - od.discount)
                        )
                        /
                        SUM(
                            SUM(
                                od.unit_price * od.quantity * (1 - od.discount)
                            )
                        ) OVER ()
                        * 100
                    )::numeric,
                    2
                ) AS revenue_percentage

            FROM orders o

            JOIN order_details od
                ON o.order_id = od.order_id

            JOIN customers c
                ON o.customer_id = c.customer_id

            GROUP BY c.country

            ORDER BY total_revenue DESC
            """,
            connection
        )

        return jsonify(
            country_revenue.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()



@sales_bp.route("/discount-analysis")
def get_discount_analysis():
    connection = None

    try:
        connection = get_db_connection()

        discount_analysis = pd.read_sql_query(
            """
            WITH order_revenue AS (
                SELECT
                    order_id,
                    SUM(unit_price * quantity) AS gross_revenue,
                    SUM(unit_price * quantity * discount) AS discount_amount,
                    SUM(
                        unit_price * quantity * (1 - discount)
                    ) AS net_revenue
                FROM order_details
                GROUP BY order_id
            ),

            order_summary AS (
                SELECT
                    order_id,
                    gross_revenue,
                    discount_amount,
                    net_revenue,
                    CASE
                        WHEN discount_amount > 0
                        THEN 'Discounted'
                        ELSE 'Not Discounted'
                    END AS discount_status
                FROM order_revenue
            )

            SELECT
                discount_status,
                COUNT(*) AS total_orders,

                ROUND(SUM(gross_revenue)::numeric, 2)
                    AS gross_revenue,

                ROUND(SUM(discount_amount)::numeric, 2)
                    AS discount_amount,

                ROUND(SUM(net_revenue)::numeric, 2)
                    AS net_revenue,

                ROUND(
                    (AVG(net_revenue))::numeric,
                    2
                ) AS average_order_value,

                ROUND(
                    (
                        SUM(net_revenue)
                        / SUM(SUM(net_revenue)) OVER ()
                        * 100
                    )::numeric,
                    2
                ) AS revenue_percentage

            FROM order_summary

            GROUP BY discount_status

            ORDER BY discount_status DESC
            """,
            connection
        )

        return jsonify(
            discount_analysis.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

