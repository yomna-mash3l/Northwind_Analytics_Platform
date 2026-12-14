
def get_operations_kpis(orders):

    total_orders = orders["order_id"].nunique()

    shipped_orders = orders["shipped_date"].notna().sum()

    unshipped_orders = orders["shipped_date"].isna().sum()

    late_orders = orders["is_late"].eq(True).sum()

    late_shipping_rate = (
        late_orders / shipped_orders * 100
        if shipped_orders > 0 else 0
    )

    shipped_data = orders[
        orders["shipped_date"].notna()
    ]

    average_preparation_days = (
        shipped_data["preparation_days"].mean()
        if not shipped_data.empty else 0
    )

    return {
        "total_orders": int(total_orders),
        "shipped_orders": int(shipped_orders),
        "unshipped_orders": int(unshipped_orders),
        "late_orders": int(late_orders),
        "late_shipping_rate": late_shipping_rate,
        "average_preparation_days": average_preparation_days
    }
