
import pandas as pd


def get_customer_kpis(customers, orders, sales_details):

    total_customers = customers["customer_id"].nunique()

    active_customers = orders["customer_id"].nunique()

    inactive_customers = (
        total_customers - active_customers
    )

    customer_revenue = (
        sales_details
        .groupby("customer_id")["net_revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    total_revenue = customer_revenue.sum()

    top_5_revenue = customer_revenue.head(5).sum()
    top_10_revenue = customer_revenue.head(10).sum()
    top_20_revenue = customer_revenue.head(20).sum()

    return {
        "total_customers": int(total_customers),
        "active_customers": int(active_customers),
        "inactive_customers": int(inactive_customers),

        "top_5_revenue_contribution": (
            top_5_revenue / total_revenue * 100
            if total_revenue > 0 else 0
        ),

        "top_10_revenue_contribution": (
            top_10_revenue / total_revenue * 100
            if total_revenue > 0 else 0
        ),

        "top_20_revenue_contribution": (
            top_20_revenue / total_revenue * 100
            if total_revenue > 0 else 0
        )
    }


def get_customers_by_country(customers):

    country_analysis = (
        customers
        .groupby("country")
        .agg(
            total_customers=("customer_id", "nunique")
        )
        .reset_index()
        .sort_values(
            "total_customers",
            ascending=False
        )
    )

    total_customers = country_analysis["total_customers"].sum()

    country_analysis["customer_percentage"] = (
        country_analysis["total_customers"]
        / total_customers * 100
        if total_customers > 0 else 0
    )

    return country_analysis


def get_top_10_customers(customers, orders, sales_details):

    customer_revenue = (
        sales_details
        .groupby("customer_id")
        .agg(
            total_revenue=("net_revenue", "sum")
        )
        .reset_index()
    )

    customer_orders = (
        orders
        .groupby("customer_id")
        .agg(
            total_orders=("order_id", "nunique")
        )
        .reset_index()
    )

    top_customers = (
        customer_revenue
        .merge(
            customer_orders,
            on="customer_id",
            how="left"
        )
        .merge(
            customers[
                ["customer_id", "company_name", "country"]
            ],
            on="customer_id",
            how="left"
        )
    )

    top_customers["average_order_value"] = (
        top_customers["total_revenue"]
        / top_customers["total_orders"]
    )

    total_revenue = top_customers["total_revenue"].sum()

    top_customers["revenue_percentage"] = (
        top_customers["total_revenue"]
        / total_revenue * 100
        if total_revenue > 0 else 0
    )

    top_customers = top_customers.sort_values(
        "total_revenue",
        ascending=False
    )

    return top_customers.head(10).reset_index(drop=True)


def get_customers_with_no_orders(customers, orders):

    active_customer_ids = orders["customer_id"].unique()

    inactive_customers = (
        customers[
            ~customers["customer_id"].isin(active_customer_ids)
        ][
            ["customer_id", "company_name", "country"]
        ]
        .reset_index(drop=True)
    )

    return inactive_customers


def get_customer_revenue_concentration(sales_details):

    customer_revenue = (
        sales_details
        .groupby("customer_id")["net_revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    total_revenue = customer_revenue.sum()

    if total_revenue <= 0:
        return pd.DataFrame(
            columns=[
                "customer_group",
                "revenue",
                "revenue_percentage"
            ]
        )

    customer_revenue_percentage = (
        customer_revenue / total_revenue * 100
    )

    concentration = pd.DataFrame({
        "customer_group": ["Top 5", "Top 10", "Top 20"],

        "revenue": [
            customer_revenue.head(5).sum(),
            customer_revenue.head(10).sum(),
            customer_revenue.head(20).sum()
        ],

        "revenue_percentage": [
            customer_revenue_percentage.head(5).sum(),
            customer_revenue_percentage.head(10).sum(),
            customer_revenue_percentage.head(20).sum()
        ]
    })

    return concentration


def get_customer_frequency_segments(orders, sales_details):

    customer_orders = (
        orders
        .groupby("customer_id")
        .agg(
            total_orders=("order_id", "nunique")
        )
        .reset_index()
    )

    customer_revenue = (
        sales_details
        .groupby("customer_id")
        .agg(
            total_revenue=("net_revenue", "sum")
        )
        .reset_index()
    )

    customer_frequency = customer_orders.merge(
        customer_revenue,
        on="customer_id",
        how="left"
    )

    customer_frequency["purchase_segment"] = pd.cut(
        customer_frequency["total_orders"],
        bins=[0, 1, 5, 10, float("inf")],
        labels=[
            "One-time",
            "Occasional",
            "Regular",
            "Frequent"
        ]
    )

    frequency_segments = (
        customer_frequency
        .groupby(
            "purchase_segment",
            observed=False
        )
        .agg(
            total_customers=("customer_id", "nunique"),
            total_revenue=("total_revenue", "sum"),
            average_orders=("total_orders", "mean")
        )
        .reset_index()
    )

    return frequency_segments
