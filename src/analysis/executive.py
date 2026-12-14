
def get_executive_kpis(
    orders,
    order_details,
    products,
    customers,
    employees,
    categories,
    suppliers
):
    # Calculate revenue metrics
    gross_revenue = (
        order_details["unit_price"] *
        order_details["quantity"]
    ).sum()

    discount_amount = (
        order_details["unit_price"] *
        order_details["quantity"] *
        order_details["discount"]
    ).sum()

    total_revenue = gross_revenue - discount_amount

    # Calculate order metrics
    total_orders = orders["order_id"].nunique()

    average_order_value = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    # Calculate customer metrics
    total_customers = customers["customer_id"].nunique()
    active_customers = orders["customer_id"].nunique()

    # Return KPI results
    return {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "average_order_value": average_order_value,
        "total_customers": total_customers,
        "active_customers": active_customers,
        "total_products": products["product_id"].nunique(),
        "total_employees": employees["employee_id"].nunique(),
        "total_categories": categories["category_id"].nunique(),
        "total_suppliers": suppliers["supplier_id"].nunique()
    }
