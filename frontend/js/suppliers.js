
async function loadSupplierKPIs() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/suppliers/kpis"
        );

        const data = await response.json();

        document.getElementById("total-suppliers").textContent =
            data.total_suppliers;

        document.getElementById("total-products").textContent =
            data.total_products;

        document.getElementById("products-needing-reorder").textContent =
            data.products_needing_reorder;

        document.getElementById("out-of-stock-products").textContent =
            data.out_of_stock_products;

    } catch (error) {

        console.error("Error loading supplier KPIs:", error);

    }

}

loadSupplierKPIs();

async function loadTopSuppliersRevenue() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/suppliers/top-by-revenue"
        );

        const data = await response.json();

        const labels = data.map(
            supplier => supplier.company_name
        );

        const revenues = data.map(
            supplier => supplier.total_revenue
        );

        const ctx = document.getElementById(
            "topSuppliersRevenueChart"
        );

        new Chart(ctx, {
            type: "bar",

            data: {
                labels: labels,

                datasets: [{
                    label: "Net Revenue",
                    data: revenues,
                    backgroundColor: "#486A82",
                    borderRadius: 6,
                    barThickness: 22
                }]
            },

            options: {
                indexAxis: "y",

                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        display: false
                    },

                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                return "$" + context.raw.toLocaleString(
                                    "en-US",
                                    {
                                        minimumFractionDigits: 2,
                                        maximumFractionDigits: 2
                                    }
                                );
                            }
                        }
                    }
                },

                scales: {
                    x: {
                        beginAtZero: true,
                        ticks: {
                            callback: function(value) {
                                return "$" + (value / 1000) + "K";
                            }
                        }
                    },

                    y: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });

    } catch (error) {

        console.error("Error loading top suppliers revenue:", error);

    }

}
loadTopSuppliersRevenue();


async function loadSupplierInventoryStatus() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/suppliers/inventory-status"
        );

        const data = await response.json();

        const labels = data.map(
            supplier => supplier.company_name
        );

        const sufficientStock = data.map(
            supplier => supplier.sufficient_stock_products
        );

        const needsReorder = data.map(
            supplier => supplier.products_needing_reorder
        );

        const outOfStock = data.map(
            supplier => supplier.out_of_stock_products
        );

        const ctx = document.getElementById(
            "supplierInventoryChart"
        );

        new Chart(ctx, {

            type: "bar",

            data: {
                labels: labels,

                datasets: [

                    {
                        label: "Sufficient Stock",
                        data: sufficientStock,
                        backgroundColor: "#278CBA"
                    },

                    {
                        label: "Needs Reorder",
                        data: needsReorder,
                        backgroundColor: "#F2A541"
                    },

                    {
                        label: "Out of Stock",
                        data: outOfStock,
                        backgroundColor: "#D95D5D"
                    }

                ]
            },

            options: {

                indexAxis: "y",

                responsive: true,
                maintainAspectRatio: false,

                scales: {

                    x: {
                        stacked: true,
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: "Number of Products"
                        }
                    },

                    y: {
                        stacked: true,
                        grid: {
                            display: false
                        }
                    }

                },

                plugins: {

                    legend: {
                        position: "top"
                    },

                    tooltip: {
                        mode: "index",
                        intersect: false
                    }

                }

            }

        });

    } catch (error) {

        console.error(
            "Error loading supplier inventory status:",
            error
        );

    }

}
loadSupplierInventoryStatus();


async function loadSupplierStockAlerts() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/suppliers/stock-alerts"
        );

        const data = await response.json();

        const tableBody = document.getElementById(
            "supplierStockAlerts"
        );

        tableBody.innerHTML = "";

        data.forEach(product => {

            const row = document.createElement("tr");

            const statusClass =
                product.stock_status === "Out of Stock"
                    ? "out-of-stock"
                    : "needs-reorder";

            row.innerHTML = `
                <td>${product.company_name}</td>
                <td>${product.product_name}</td>
                <td>${product.units_in_stock}</td>
                <td>${product.reorder_level}</td>
                <td>${product.units_on_order}</td>
                <td>
                    <span class="${statusClass}">
                        ${product.stock_status}
                    </span>
                </td>
            `;

            tableBody.appendChild(row);

        });

    } catch (error) {

        console.error(
            "Error loading supplier stock alerts:",
            error
        );

    }

}
loadSupplierStockAlerts();


async function loadSupplierRevenueQuantity() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/suppliers/revenue-quantity"
        );

        const data = await response.json();

        const labels = data.map(
            supplier => supplier.company_name
        );

        const revenues = data.map(
            supplier => supplier.total_revenue
        );

        const quantities = data.map(
            supplier => supplier.total_quantity_sold
        );

        const ctx = document.getElementById(
            "supplierRevenueQuantityChart"
        );

        new Chart(ctx, {

            data: {
                labels: labels,

                datasets: [

                    {
                        type: "bar",
                        label: "Net Revenue",
                        data: revenues,
                        backgroundColor: "#486A82",
                        borderRadius: 5,
                        xAxisID: "x",
                        order: 2
                    },

                    {
                        type: "line",
                        label: "Quantity Sold",
                        data: quantities,
                        borderColor: "#16A394",
                        backgroundColor: "#16A394",
                        pointBackgroundColor: "#16A394",
                        pointRadius: 4,
                        tension: 0.3,
                        xAxisID: "x1",
                        order: 1
                    }

                ]
            },

            options: {

                indexAxis: "y",

                responsive: true,
                maintainAspectRatio: false,

                interaction: {
                    mode: "index",
                    intersect: false
                },

                scales: {

                    x: {
                        type: "linear",
                        position: "bottom",
                        beginAtZero: true,

                        title: {
                            display: true,
                            text: "Net Revenue ($)"
                        },

                        ticks: {
                            callback: function(value) {
                                return "$" + (value / 1000) + "K";
                            }
                        }
                    },

                    x1: {
                        type: "linear",
                        position: "top",
                        beginAtZero: true,

                        grid: {
                            drawOnChartArea: false
                        },

                        title: {
                            display: true,
                            text: "Quantity Sold"
                        }
                    },

                    y: {
                        type: "category",

                        grid: {
                            display: false
                        }
                    }

                },

                plugins: {

                    legend: {
                        position: "top"
                    },

                    tooltip: {
                        callbacks: {
                            label: function(context) {

                                if (context.dataset.label === "Net Revenue") {

                                    return "Net Revenue: $" +
                                        context.raw.toLocaleString("en-US", {
                                            minimumFractionDigits: 2,
                                            maximumFractionDigits: 2
                                        });

                                }

                                return "Quantity Sold: " +
                                    context.raw.toLocaleString("en-US");

                            }
                        }
                    }

                }

            }

        });

    } catch (error) {

        console.error(
            "Error loading supplier revenue and quantity:",
            error
        );

    }

}
loadSupplierRevenueQuantity();


async function loadSupplierInsights() {

    try {

        const [
            revenueResponse,
            productsResponse,
            inventoryResponse
        ] = await Promise.all([

            fetch("http://127.0.0.1:5000/api/suppliers/revenue-quantity"),

            fetch("http://127.0.0.1:5000/api/suppliers/products-per-supplier"),

            fetch("http://127.0.0.1:5000/api/suppliers/inventory-status")

        ]);

        if (
            !revenueResponse.ok ||
            !productsResponse.ok ||
            !inventoryResponse.ok
        ) {
            throw new Error("Failed to fetch supplier insights data");
        }

        const revenueData = await revenueResponse.json();
        const productsData = await productsResponse.json();
        const inventoryData = await inventoryResponse.json();

        // Highest Revenue Supplier
        const topRevenueSupplier = revenueData[0];

        // Supplier with the Most Products
        const topProductSupplier = productsData.reduce(
            (best, item) =>
                Number(item.total_products) > Number(best.total_products)
                    ? item
                    : best
        );

        // Supplier with the Most Stock Alerts
        const highestAlertsSupplier = inventoryData.reduce(
            (best, item) => {

                const currentAlerts =
                    Number(item.products_needing_reorder) +
                    Number(item.out_of_stock_products);

                const bestAlerts =
                    Number(best.products_needing_reorder) +
                    Number(best.out_of_stock_products);

                return currentAlerts > bestAlerts ? item : best;

            }
        );

        // Supplier with the Lowest Stock Availability
        const lowestAvailabilitySupplier = inventoryData
            .filter(item => Number(item.total_products) > 0)
            .map(item => ({

                ...item,

                availabilityRate:
                    (Number(item.sufficient_stock_products) /
                    Number(item.total_products)) * 100

            }))
            .reduce((worst, item) =>
                item.availabilityRate < worst.availabilityRate
                    ? item
                    : worst
            );

        const formatCurrency = value =>
            new Intl.NumberFormat("en-US", {
                style: "currency",
                currency: "USD",
                notation: "compact",
                maximumFractionDigits: 2
            }).format(value);

        const insights = [

            {
                title: "Highest Revenue Supplier",
                value: topRevenueSupplier.company_name,
                description: `Generated ${formatCurrency(topRevenueSupplier.total_revenue)} in net revenue.`
            },

            {
                title: "Largest Product Portfolio",
                value: topProductSupplier.company_name,
                description: `Supplies ${topProductSupplier.total_products} products.`
            },

            {
                title: "Highest Stock Alerts",
                value: highestAlertsSupplier.company_name,
                description: `${Number(highestAlertsSupplier.products_needing_reorder) + Number(highestAlertsSupplier.out_of_stock_products)} products require attention.`
            },

            {
                title: "Lowest Stock Availability",
                value: lowestAvailabilitySupplier.company_name,
                description: `Only ${lowestAvailabilitySupplier.availabilityRate.toFixed(2)}% of its products have sufficient stock.`
            }

        ];

        const container = document.getElementById("supplierInsights");

        container.innerHTML = insights.map(insight => `
            <div class="report-card">
                <h3>${insight.title}</h3>
                <h2>${insight.value}</h2>
                <p>${insight.description}</p>
            </div>
        `).join("");

    } catch (error) {

        console.error(
            "Error loading supplier insights:",
            error
        );

    }

}

loadSupplierInsights();
