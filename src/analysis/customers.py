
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
