
def get_product_kpis(products):

    total_products = products["product_id"].nunique()

    active_products = (
        (products["discontinued"] == 0).sum()
    )

    discontinued_products = (
        (products["discontinued"] == 1).sum()
    )

    out_of_stock_products = (
        (products["stock_status"] == "Out of Stock").sum()
    )

    products_needing_reorder = (
        (products["stock_status"] == "Needs Reorder").sum()
    )

    total_replenishment_alerts = (
        products["needs_reorder"].sum()
    )

    total_stock = products["units_in_stock"].sum()

    total_units_on_order = products["units_on_order"].sum()

    return {
        "total_products": int(total_products),
        "active_products": int(active_products),
        "discontinued_products": int(discontinued_products),
        "out_of_stock_products": int(out_of_stock_products),
        "products_needing_reorder": int(products_needing_reorder),
        "total_replenishment_alerts": int(total_replenishment_alerts),
        "total_stock": int(total_stock),
        "total_units_on_order": int(total_units_on_order)
    }
