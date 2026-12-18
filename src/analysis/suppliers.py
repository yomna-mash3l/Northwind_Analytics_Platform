
def get_supplier_kpis(suppliers, products):

    total_suppliers = suppliers["supplier_id"].nunique()

    total_products = products["product_id"].nunique()

    out_of_stock_products = (
        products["stock_status"] == "Out of Stock"
    ).sum()

    products_needing_reorder = (
        products["stock_status"] == "Needs Reorder"
    ).sum()

    total_replenishment_alerts = (
        products["needs_reorder"].sum()
    )

    return {
        "total_suppliers": int(total_suppliers),
        "total_products": int(total_products),
        "out_of_stock_products": int(out_of_stock_products),
        "products_needing_reorder": int(products_needing_reorder),
        "total_replenishment_alerts": int(total_replenishment_alerts)
    }

def get_top_suppliers_by_revenue(sales_details):

    sales_details = sales_details.copy()

    sales_details["revenue"] = (
        sales_details["unit_price"]
        * sales_details["quantity"]
        * (1 - sales_details["discount"])
    )

    top_suppliers = (
        sales_details
        .groupby("company_name", as_index=False)
        .agg(
            total_revenue=("revenue", "sum"),
            total_quantity_sold=("quantity", "sum"),
            total_products=("product_id", "nunique")
        )
        .sort_values(
            "total_revenue",
            ascending=False
        )
        .head(10)
    )

    return top_suppliers.round(2).to_dict(orient="records")

def get_supplier_revenue_quantity(sales_details):

    sales_details = sales_details.copy()

    sales_details["revenue"] = (
        sales_details["unit_price"]
        * sales_details["quantity"]
        * (1 - sales_details["discount"])
    )

    result = (
        sales_details
        .groupby("company_name", as_index=False)
        .agg(
            total_revenue=("revenue", "sum"),
            total_quantity_sold=("quantity", "sum")
        )
        .sort_values(
            "total_revenue",
            ascending=False
        )
    )

    return result.round(2).to_dict(orient="records")


def get_products_per_supplier(supplier_products):

    result = (
        supplier_products
        .groupby("company_name", as_index=False)
        .agg(
            total_products=("product_id", "nunique")
        )
        .sort_values(
            "total_products",
            ascending=False
        )
    )

    return result.to_dict(orient="records")


def get_supplier_inventory_status(supplier_products):

    result = (
        supplier_products
        .groupby("company_name", as_index=False)
        .agg(
            total_products=("product_id", "nunique"),
            sufficient_stock_products=(
                "stock_status",
                lambda x: (x == "Sufficient Stock").sum()
            ),
            products_needing_reorder=(
                "stock_status",
                lambda x: (x == "Needs Reorder").sum()
            ),
            out_of_stock_products=(
                "stock_status",
                lambda x: (x == "Out of Stock").sum()
            ),
            total_units_in_stock=("units_in_stock", "sum"),
            total_units_on_order=("units_on_order", "sum")
        )
        .sort_values(
            "out_of_stock_products",
            ascending=False
        )
    )

    return result.to_dict(orient="records")

def get_supplier_stock_alerts(supplier_products):

    alerts = supplier_products[
        supplier_products["stock_status"] != "Sufficient Stock"
    ].copy()

    result = (
        alerts[
            [
                "company_name",
                "product_name",
                "units_in_stock",
                "reorder_level",
                "units_on_order",
                "stock_status"
            ]
        ]
        .sort_values(
            ["stock_status", "company_name"]
        )
    )

    return result.to_dict(orient="records")
