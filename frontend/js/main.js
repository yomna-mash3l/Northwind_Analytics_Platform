
async function loadExecutiveKPIs() {
    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/executive/kpis"
        );

        if (!response.ok) {
            throw new Error("Failed to fetch executive KPIs");
        }

        const data = await response.json();
        const formatCurrency = value =>
            new Intl.NumberFormat("en-US", {
                style: "currency",
                currency: "USD",
                notation: "compact",
                maximumFractionDigits: 2
            }).format(value);

        document.getElementById("total-revenue").textContent =
            formatCurrency(data.total_revenue);

        document.getElementById("total-orders").textContent =
            Number(data.total_orders).toLocaleString("en-US");

        document.getElementById("total-customers").textContent =
            Number(data.total_customers).toLocaleString("en-US");

        document.getElementById("average-order-value").textContent =
            formatCurrency(data.average_order_value);

    } catch (error) {
        console.error("Error loading executive KPIs:", error);
    }
}

loadExecutiveKPIs();
