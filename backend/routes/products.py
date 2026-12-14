
import pandas as pd
import numpy as np
from flask import Blueprint, jsonify

from src.database.connection import get_db_connection
from src.analysis.products import get_product_kpis


products_bp = Blueprint("products", __name__)


@products_bp.route("/kpis")
def get_products_overview():

    connection = None

    try:
        connection = get_db_connection()

        products = pd.read_sql_query(
            """
            SELECT
                product_id,
                discontinued,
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

        kpis = get_product_kpis(products=products)

        return jsonify(kpis)

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
@products_bp.route("/top-products")
def get_top_products():

    connection = None

    try:
        connection = get_db_connection()

        top_products = pd.read_sql_query(
            """
            SELECT
                p.product_id,
                p.product_name,
                c.category_name,

                ROUND(
                    SUM(
                        od.unit_price * od.quantity * (1 - od.discount)
                    )::numeric,
                    2
                ) AS total_revenue,

                SUM(od.quantity) AS total_quantity_sold,

                COUNT(DISTINCT od.order_id) AS total_orders

            FROM products p

            JOIN categories c
                ON p.category_id = c.category_id

            JOIN order_details od
                ON p.product_id = od.product_id

            GROUP BY
                p.product_id,
                p.product_name,
                c.category_name

            ORDER BY total_revenue DESC

            LIMIT 10
            """,
            connection
        )

        return jsonify(
            top_products.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
@products_bp.route("/category-performance")
def get_category_performance():

    connection = None

    try:
        connection = get_db_connection()

        category_performance = pd.read_sql_query(
            """
            WITH category_sales AS (
                SELECT
                    c.category_id,
                    c.category_name,
                    COUNT(DISTINCT p.product_id) AS total_products,

                    SUM(
                        od.unit_price * od.quantity * (1 - od.discount)
                    ) AS total_revenue,

                    SUM(od.quantity) AS total_quantity_sold

                FROM categories c

                JOIN products p
                    ON c.category_id = p.category_id

                JOIN order_details od
                    ON p.product_id = od.product_id

                GROUP BY
                    c.category_id,
                    c.category_name
            )

            SELECT
                category_name,
                total_products,

                ROUND(total_revenue::numeric, 2)
                    AS total_revenue,

                total_quantity_sold,

                ROUND(
                    (
                        total_revenue
                        / SUM(total_revenue) OVER ()
                        * 100
                    )::numeric,
                    2
                ) AS revenue_percentage

            FROM category_sales

            ORDER BY total_revenue DESC
            """,
            connection
        )

        return jsonify(
            category_performance.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
@products_bp.route("/inventory-analysis")
def get_inventory_analysis():

    connection = None

    try:
        connection = get_db_connection()

        inventory = pd.read_sql_query(
            """
            SELECT
                product_id,
                product_name,
                units_in_stock,
                units_on_order,
                reorder_level,

                CASE
                    WHEN units_in_stock = 0
                        THEN 'Out of Stock'

                    WHEN units_in_stock <= reorder_level
                        THEN 'Needs Reorder'

                    ELSE 'Sufficient Stock'
                END AS stock_status

            FROM products

            ORDER BY
                CASE
                    WHEN units_in_stock = 0 THEN 1
                    WHEN units_in_stock <= reorder_level THEN 2
                    ELSE 3
                END,
                units_in_stock ASC
            """,
            connection
        )

        return jsonify(
            inventory.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
@products_bp.route("/lifecycle-performance")
def get_lifecycle_performance():

    connection = None

    try:
        connection = get_db_connection()

        lifecycle = pd.read_sql_query(
            """
            WITH product_sales AS (
                SELECT
                    p.product_id,
                    p.discontinued,

                    COALESCE(
                        SUM(
                            od.unit_price * od.quantity * (1 - od.discount)
                        ),
                        0
                    ) AS total_revenue,

                    COALESCE(SUM(od.quantity), 0)
                        AS total_quantity_sold,

                    COUNT(DISTINCT od.order_id)
                        AS total_orders

                FROM products p

                LEFT JOIN order_details od
                    ON p.product_id = od.product_id

                GROUP BY
                    p.product_id,
                    p.discontinued
            )

            SELECT
                CASE
                    WHEN discontinued = 1 THEN 'Discontinued'
                    ELSE 'Active'
                END AS product_status,

                COUNT(*) AS total_products,

                ROUND(SUM(total_revenue)::numeric, 2)
                    AS total_revenue,

                SUM(total_quantity_sold)
                    AS total_quantity_sold,

                SUM(total_orders)
                    AS total_orders,

                ROUND(
                    (
                        SUM(total_revenue)
                        / NULLIF(SUM(SUM(total_revenue)) OVER (), 0)
                        * 100
                    )::numeric,
                    2
                ) AS revenue_percentage

            FROM product_sales

            GROUP BY discontinued

            ORDER BY discontinued
            """,
            connection
        )

        return jsonify(
            lifecycle.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()
@products_bp.route("/revenue-concentration")
def get_product_revenue_concentration():

    connection = None

    try:
        connection = get_db_connection()

        concentration = pd.read_sql_query(
            """
            WITH product_revenue AS (
                SELECT
                    p.product_id,
                    p.product_name,

                    COALESCE(
                        SUM(
                            od.unit_price * od.quantity * (1 - od.discount)
                        ),
                        0
                    ) AS total_revenue

                FROM products p

                LEFT JOIN order_details od
                    ON p.product_id = od.product_id

                GROUP BY
                    p.product_id,
                    p.product_name
            ),

            revenue_metrics AS (
                SELECT
                    product_id,
                    product_name,
                    total_revenue,

                    SUM(total_revenue) OVER ()
                        AS overall_revenue,

                    SUM(total_revenue) OVER (
                        ORDER BY total_revenue DESC, product_id
                        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
                    ) AS cumulative_revenue

                FROM product_revenue
            )

            SELECT
                product_id,
                product_name,

                ROUND(total_revenue::numeric, 2)
                    AS total_revenue,

                ROUND(
                    (total_revenue / NULLIF(overall_revenue, 0) * 100)::numeric,
                    2
                ) AS revenue_percentage,

                ROUND(cumulative_revenue::numeric, 2)
                    AS cumulative_revenue,

                ROUND(
                    (
                        cumulative_revenue
                        / NULLIF(overall_revenue, 0)
                        * 100
                    )::numeric,
                    2
                ) AS cumulative_revenue_percentage,

                CASE
                    WHEN cumulative_revenue - total_revenue < overall_revenue * 0.80
                    THEN 'Top 80% Revenue Group'
                    ELSE 'Remaining Products'
                END AS pareto_group

            FROM revenue_metrics

            ORDER BY total_revenue DESC, product_id
            """,
            connection
        )

        return jsonify(
            concentration.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()