
import pandas as pd
from flask import Blueprint, jsonify

from src.database.connection import get_db_connection
from src.analysis.customers import get_customer_kpis

customers_bp = Blueprint("customers", __name__)


@customers_bp.route("/kpis")
def get_customers_overview():
    connection = None

    try:
        connection = get_db_connection()

        customers = pd.read_sql_query(
            """
            SELECT customer_id
            FROM customers
            """,
            connection
        )

        orders = pd.read_sql_query(
            """
            SELECT customer_id
            FROM orders
            """,
            connection
        )

        sales_details = pd.read_sql_query(
            """
            SELECT
                o.customer_id,
                SUM(
                    od.unit_price * od.quantity * (1 - od.discount)
                ) AS net_revenue
            FROM orders o
            JOIN order_details od
                ON o.order_id = od.order_id
            GROUP BY o.customer_id
            """,
            connection
        )

        kpis = get_customer_kpis(
            customers=customers,
            orders=orders,
            sales_details=sales_details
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
@customers_bp.route("/revenue-analysis")
def get_customer_revenue_analysis():

    connection = None

    try:
        connection = get_db_connection()

        customer_revenue = pd.read_sql_query(
            """
            WITH customer_sales AS (
                SELECT
                    c.customer_id,
                    c.company_name,
                    c.country,

                    COUNT(DISTINCT o.order_id) AS total_orders,

                    SUM(
                        od.unit_price * od.quantity * (1 - od.discount)
                    ) AS total_revenue

                FROM customers c

                LEFT JOIN orders o
                    ON c.customer_id = o.customer_id

                LEFT JOIN order_details od
                    ON o.order_id = od.order_id

                GROUP BY
                    c.customer_id,
                    c.company_name,
                    c.country
            )

            SELECT
                customer_id,
                company_name,
                country,
                total_orders,

                ROUND(total_revenue::numeric, 2)
                    AS total_revenue,

                ROUND(
                    (
                        total_revenue / NULLIF(total_orders, 0)
                    )::numeric,
                    2
                ) AS average_order_value,

                ROUND(
                    (
                        total_revenue
                        / NULLIF(SUM(total_revenue) OVER (), 0)
                        * 100
                    )::numeric,
                    2
                ) AS revenue_percentage

            FROM customer_sales

            ORDER BY total_revenue DESC NULLS LAST
            """,
            connection
        )
        customer_revenue = customer_revenue.astype(object).where(
        pd.notna(customer_revenue),
        None
       )
        return jsonify(
            customer_revenue.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@customers_bp.route("/segmentation")
def get_customer_segmentation():

    connection = None

    try:
        connection = get_db_connection()

        customer_revenue = pd.read_sql_query(
            """
            SELECT
                c.customer_id,
                c.company_name,

                SUM(
                    od.unit_price * od.quantity * (1 - od.discount)
                ) AS total_revenue

            FROM customers c

            JOIN orders o
                ON c.customer_id = o.customer_id

            JOIN order_details od
                ON o.order_id = od.order_id

            GROUP BY
                c.customer_id,
                c.company_name
            """,
            connection
        )

        # Assign customers to revenue quartiles
        segment_labels = [
            "Low Value",
            "Medium-Low Value",
            "Medium-High Value",
            "High Value"
        ]

        customer_revenue["revenue_segment"] = pd.qcut(
            customer_revenue["total_revenue"].rank(method="first"),
            q=4,
            labels=segment_labels
        )

        # Summarize each segment
        segmentation = (
            customer_revenue
            .groupby("revenue_segment", observed=False)
            .agg(
                customer_count=("customer_id", "count"),
                total_revenue=("total_revenue", "sum"),
                average_customer_revenue=("total_revenue", "mean"),
                min_customer_revenue=("total_revenue", "min"),
                max_customer_revenue=("total_revenue", "max")
            )
            .reset_index()
        )

        # Calculate percentages
        total_revenue = customer_revenue["total_revenue"].sum()
        total_customers = len(customer_revenue)

        segmentation["customer_percentage"] = (
            segmentation["customer_count"] / total_customers * 100
        )

        segmentation["revenue_percentage"] = (
            segmentation["total_revenue"] / total_revenue * 100
        )

        # Round numerical values
        numeric_columns = [
            "total_revenue",
            "average_customer_revenue",
            "min_customer_revenue",
            "max_customer_revenue",
            "customer_percentage",
            "revenue_percentage"
        ]

        segmentation[numeric_columns] = segmentation[numeric_columns].round(2)

        return jsonify(
            segmentation.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@customers_bp.route("/country-analysis")
def get_customer_country_analysis():

    connection = None

    try:
        connection = get_db_connection()

        country_analysis = pd.read_sql_query(
            """
            WITH country_customers AS (
                SELECT
                    country,
                    COUNT(customer_id) AS total_customers
                FROM customers
                GROUP BY country
            ),

            customer_sales AS (
                SELECT
                    c.customer_id,
                    c.country,
                    SUM(
                        od.unit_price * od.quantity * (1 - od.discount)
                    ) AS total_revenue

                FROM customers c

                JOIN orders o
                    ON c.customer_id = o.customer_id

                JOIN order_details od
                    ON o.order_id = od.order_id

                GROUP BY
                    c.customer_id,
                    c.country
            ),

            country_revenue AS (
                SELECT
                    country,
                    SUM(total_revenue) AS total_revenue,
                    AVG(total_revenue) AS average_revenue_per_customer
                FROM customer_sales
                GROUP BY country
            )

            SELECT
                cc.country,
                cc.total_customers,

                ROUND(
                    COALESCE(cr.total_revenue, 0)::numeric,
                    2
                ) AS total_revenue,

                ROUND(
                    cr.average_revenue_per_customer::numeric,
                    2
                ) AS average_revenue_per_customer,

                ROUND(
                    (
                        cr.total_revenue
                        / NULLIF(SUM(cr.total_revenue) OVER (), 0)
                        * 100
                    )::numeric,
                    2
                ) AS revenue_percentage

            FROM country_customers cc

            LEFT JOIN country_revenue cr
                ON cc.country = cr.country

            ORDER BY total_revenue DESC NULLS LAST
            """,
            connection
        )

        return jsonify(
            country_analysis.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@customers_bp.route("/order-behavior")
def get_customer_order_behavior():

    connection = None

    try:
        connection = get_db_connection()

        order_behavior = pd.read_sql_query(
            """
            WITH customer_orders AS (
                SELECT
                    c.customer_id,
                    c.company_name,
                    COUNT(DISTINCT o.order_id) AS total_orders,

                    SUM(
                        od.unit_price * od.quantity * (1 - od.discount)
                    ) AS total_revenue

                FROM customers c

                JOIN orders o
                    ON c.customer_id = o.customer_id

                JOIN order_details od
                    ON o.order_id = od.order_id

                GROUP BY
                    c.customer_id,
                    c.company_name
            )

            SELECT
                customer_id,
                company_name,
                total_orders,

                ROUND(
                    total_revenue::numeric,
                    2
                ) AS total_revenue,

                ROUND(
                    (total_revenue / NULLIF(total_orders, 0))::numeric,
                    2
                ) AS average_order_value

            FROM customer_orders

            ORDER BY total_orders DESC, total_revenue DESC
            """,
            connection
        )

        return jsonify(
            order_behavior.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@customers_bp.route("/purchase-frequency")
def get_customer_purchase_frequency():

    connection = None

    try:
        connection = get_db_connection()

        purchase_frequency = pd.read_sql_query(
            """
            WITH customer_orders AS (
                SELECT
                    c.customer_id,

                    COUNT(DISTINCT o.order_id) AS total_orders,

                    SUM(
                        od.unit_price * od.quantity * (1 - od.discount)
                    ) AS total_revenue

                FROM customers c

                JOIN orders o
                    ON c.customer_id = o.customer_id

                JOIN order_details od
                    ON o.order_id = od.order_id

                GROUP BY c.customer_id
            ),

            customer_segments AS (
                SELECT
                    customer_id,
                    total_orders,
                    total_revenue,

                    CASE
                        WHEN total_orders BETWEEN 1 AND 5
                            THEN '1-5 Orders'

                        WHEN total_orders BETWEEN 6 AND 10
                            THEN '6-10 Orders'

                        WHEN total_orders BETWEEN 11 AND 15
                            THEN '11-15 Orders'

                        WHEN total_orders BETWEEN 16 AND 20
                            THEN '16-20 Orders'

                        ELSE 'More than 20 Orders'
                    END AS purchase_frequency

                FROM customer_orders
            ),

            frequency_summary AS (
                SELECT
                    purchase_frequency,

                    COUNT(*) AS customer_count,

                    SUM(total_orders) AS total_orders,

                    SUM(total_revenue) AS total_revenue,

                    AVG(total_revenue) AS average_customer_revenue

                FROM customer_segments

                GROUP BY purchase_frequency
            )

            SELECT
                purchase_frequency,
                customer_count,
                total_orders,

                ROUND(total_revenue::numeric, 2)
                    AS total_revenue,

                ROUND(average_customer_revenue::numeric, 2)
                    AS average_customer_revenue,

                ROUND(
                    (customer_count * 100.0 /
                    SUM(customer_count) OVER ())::numeric,
                    2
                ) AS customer_percentage,

                ROUND(
                    (total_revenue * 100.0 /
                    SUM(total_revenue) OVER ())::numeric,
                    2
                ) AS revenue_percentage

            FROM frequency_summary

            ORDER BY
                CASE purchase_frequency
                    WHEN '1-5 Orders' THEN 1
                    WHEN '6-10 Orders' THEN 2
                    WHEN '11-15 Orders' THEN 3
                    WHEN '16-20 Orders' THEN 4
                    ELSE 5
                END
            """,
            connection
        )

        return jsonify(
            purchase_frequency.to_dict(orient="records")
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()

@customers_bp.route("/retention-analysis")
def get_customer_retention():

    connection = None

    try:
        connection = get_db_connection()

        retention = pd.read_sql_query(
            """
            WITH customer_orders AS (
                SELECT
                    c.customer_id,
                    COUNT(DISTINCT o.order_id) AS total_orders

                FROM customers c

                JOIN orders o
                    ON c.customer_id = o.customer_id

                GROUP BY c.customer_id
            ),

            retention_summary AS (
                SELECT
                    COUNT(*) AS total_active_customers,

                    COUNT(*) FILTER (
                        WHERE total_orders = 1
                    ) AS one_time_customers,

                    COUNT(*) FILTER (
                        WHERE total_orders > 1
                    ) AS repeat_customers,

                    SUM(total_orders) AS total_orders

                FROM customer_orders
            )

            SELECT
                total_active_customers,
                one_time_customers,
                repeat_customers,
                total_orders,

                ROUND(
                    (repeat_customers * 100.0 /
                    NULLIF(total_active_customers, 0))::numeric,
                    2
                ) AS repeat_purchase_rate,

                ROUND(
                    (one_time_customers * 100.0 /
                    NULLIF(total_active_customers, 0))::numeric,
                    2
                ) AS one_time_purchase_rate,

                ROUND(
                    (total_orders * 1.0 /
                    NULLIF(total_active_customers, 0))::numeric,
                    2
                ) AS average_orders_per_customer

            FROM retention_summary
            """,
            connection
        )

        return jsonify(
            retention.to_dict(orient="records")[0]
        )

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if connection:
            connection.close()


