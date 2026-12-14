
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
