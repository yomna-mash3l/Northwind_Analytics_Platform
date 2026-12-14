
def get_sales_kpis(orders, order_details):

    # Revenue metrics
    gross_revenue = (
        order_details["unit_price"] *
        order_details["quantity"]
    ).sum()

    discount_amount = (
        order_details["unit_price"] *
        order_details["quantity"] *
        order_details["discount"]
    ).sum()

    net_revenue = gross_revenue - discount_amount

    discount_rate = (
        discount_amount / gross_revenue * 100
        if gross_revenue > 0 else 0
    )

    # Order metrics
    total_orders = orders["order_id"].nunique()

    average_order_value = (
        net_revenue / total_orders
        if total_orders > 0 else 0
    )

    # Discounted orders
    discounted_orders = (
        order_details
        .groupby("order_id")["discount"]
        .apply(lambda discounts: (discounts > 0).any())
        .sum()
    )

    # Shipping status
    shipped_orders = orders["shipped_date"].notna().sum()
    unshipped_orders = orders["shipped_date"].isna().sum()

    return {
        "gross_revenue": gross_revenue,
        "discount_amount": discount_amount,
        "net_revenue": net_revenue,
        "discount_rate": discount_rate,
        "total_orders": total_orders,
        "average_order_value": average_order_value,
        "discounted_orders": int(discounted_orders),
        "shipped_orders": int(shipped_orders),
        "unshipped_orders": int(unshipped_orders)
    }
