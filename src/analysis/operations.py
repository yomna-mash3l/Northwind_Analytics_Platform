
import pandas as pd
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
def get_monthly_shipping_performance(orders):

    shipped_data = orders[
        orders["shipped_date"].notna()
    ].copy()

    shipped_data["month"] = (
        shipped_data["order_date"].dt.to_period("M")
    )

    monthly_performance = (
        shipped_data.groupby("month")
        .agg(
            shipped_orders=("order_id", "nunique"),
            late_orders=("is_late", lambda x: x.eq(True).sum())
        )
        .reset_index()
    )

    monthly_performance["late_shipping_rate"] = (
        monthly_performance["late_orders"]
        / monthly_performance["shipped_orders"] * 100
    )

    monthly_performance["month"] = (
        monthly_performance["month"].dt.strftime("%b %Y")
    )

    return monthly_performance.to_dict(orient="records")

def get_shipping_company_performance(orders):

    shipped_data = orders[
        orders["shipped_date"].notna()
    ].copy()

    shipping_performance = (
        shipped_data.groupby("shipper_name")
        .agg(
            shipped_orders=("order_id", "nunique"),
            late_orders=("is_late", lambda x: x.eq(True).sum()),
            average_preparation_days=("preparation_days", "mean")
        )
        .reset_index()
    )

    shipping_performance["late_shipping_rate"] = (
        shipping_performance["late_orders"]
        / shipping_performance["shipped_orders"] * 100
    )

    return shipping_performance.to_dict(orient="records")

def get_preparation_time_distribution(orders):

    shipped_data = orders[
        orders["shipped_date"].notna()
    ].copy()

    bins = [-1, 5, 10, 15, float("inf")]

    labels = [
        "0-5 Days",
        "6-10 Days",
        "11-15 Days",
        "More than 15 Days"
    ]

    shipped_data["preparation_range"] = pd.cut(
        shipped_data["preparation_days"],
        bins=bins,
        labels=labels
    )

    distribution = (
        shipped_data["preparation_range"]
        .value_counts(sort=False)
        .reset_index()
    )

    distribution.columns = [
        "preparation_range",
        "total_orders"
    ]

    return distribution.to_dict(orient="records")
