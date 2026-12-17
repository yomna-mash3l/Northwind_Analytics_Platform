
async function loadProductKPIs() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/products/kpis"
        );

        const data = await response.json();

        document.getElementById("total-products").textContent =
            data.total_products;

        document.getElementById("active-products").textContent =
            data.active_products;

        document.getElementById("out-of-stock").textContent =
            data.out_of_stock_products;

        document.getElementById("replenishment-alerts").textContent =
            data.total_replenishment_alerts;

    } catch (error) {

        console.error("Error loading product KPIs:", error);

    }

}

loadProductKPIs();


async function loadTopProductsChart() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/products/top-products"
        );

        const data = await response.json();

        const labels = data.map(
            product => product.product_name
        );

        const revenues = data.map(
            product => product.total_revenue
        );

        new Chart(
            document.getElementById("topProductsChart"),
            {
                type: "bar",

                data: {
                    labels: labels,

                    datasets: [{
                        label: "Net Revenue",
                        data: revenues,
                        backgroundColor: "#198F87",
                        borderRadius: 6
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
                                    return "$" + context.parsed.x.toLocaleString(
                                        "en-US",
                                        { minimumFractionDigits: 2 }
                                    );
                                }
                            }
                        }
                    },

                    scales: {
                        x: {
                            beginAtZero: true
                        }
                    }
                }
            }
        );

    } catch (error) {

        console.error("Error loading top products:", error);

    }

}

loadTopProductsChart();


async function loadStockDistributionChart() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/products/inventory-analysis"
        );

        const data = await response.json();

        const stockCounts = data.reduce((counts, product) => {

    counts[product.stock_status] =
        (counts[product.stock_status] || 0) + 1;

    return counts;

}, {});

const labels = [
    "Sufficient Stock",
    "Needs Reorder",
    "Out of Stock"
];

const productCounts = labels.map(
    status => stockCounts[status] || 0
);

        new Chart(
            document.getElementById("stockDistributionChart"),
            {
                type: "doughnut",

                data: {
                    labels: labels,

                    datasets: [{
                        label: "Number of Products",
                        data: productCounts,

                        backgroundColor: [
                            "#198F87",
                            "#E6B566",
                            "#D96C6C"
                        ],

                        borderWidth: 2,
                        borderColor: "#FFFFFF"
                    }]
                },

                options: {
                    responsive: true,
                    maintainAspectRatio: false,

                    plugins: {
                        legend: {
                            position: "right"
                        },

                        tooltip: {
                            callbacks: {
                                label: function(context) {

                                    return context.label + ": " +
                                        context.parsed + " products";

                                }
                            }
                        }
                    }
                }
            }
        );

    } catch (error) {

        console.error(
            "Error loading inventory analysis:",
            error
        );

    }

}

loadStockDistributionChart();


async function loadLifecycleChart() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/products/lifecycle-performance"
        );

        const data = await response.json();

        const labels = data.map(
            product => product.product_status
        );

        const revenues = data.map(
            product => product.total_revenue
        );

        new Chart(
            document.getElementById("lifecycleChart"),
            {
                type: "bar",

                data: {
                    labels: labels,

                    datasets: [{
                        label: "Net Revenue",
                        data: revenues,

                        backgroundColor: [
                            "#198F87",
                            "#E6B566"
                        ],

                        borderRadius: 6
                    }]
                },

                options: {
                    responsive: true,
                    maintainAspectRatio: false,

                    plugins: {
                        legend: {
                            display: false
                        },

                        tooltip: {
                            callbacks: {
                                label: function(context) {

                                    return "$" +
                                        context.parsed.y.toLocaleString(
                                            "en-US",
                                            { minimumFractionDigits: 2 }
                                        );

                                }
                            }
                        }
                    },

                    scales: {
                        y: {
                            beginAtZero: true
                        }
                    }
                }
            }
        );

    } catch (error) {

        console.error(
            "Error loading lifecycle performance:",
            error
        );

    }

}

loadLifecycleChart();


async function loadRevenueConcentrationChart() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/products/revenue-concentration"
        );

        const data = await response.json();

        const labels = data.map(
            product => product.product_name
        );

        const revenuePercentages = data.map(
            product => product.revenue_percentage
        );

        const cumulativePercentages = data.map(
            product => product.cumulative_revenue_percentage
        );

        const targetLine = labels.map(() => 80);

        new Chart(
            document.getElementById("revenueConcentrationChart"),
            {
                type: "bar",

                data: {
                    labels: labels,

                    datasets: [

                        {
                            type: "bar",
                            label: "Revenue Share",
                            data: revenuePercentages,
                            backgroundColor: "#198F87",
                            borderRadius: 3,
                            yAxisID: "y",
                            order: 3
                        },

                        {
                            type: "line",
                            label: "Cumulative Revenue",
                            data: cumulativePercentages,
                            borderColor: "#E6B566",
                            backgroundColor: "#E6B566",
                            borderWidth: 2,
                            pointRadius: 1,
                            tension: 0.1,
                            yAxisID: "y1",
                            order: 2
                        },

                        {
                            type: "line",
                            label: "80% Revenue Target",
                            data: targetLine,
                            borderColor: "#D96C6C",
                            borderWidth: 2,
                            borderDash: [6, 5],
                            pointRadius: 0,
                            tension: 0,
                            yAxisID: "y1",
                            order: 1
                        }

                    ]
                },

                options: {

                    responsive: true,
                    maintainAspectRatio: false,

                    plugins: {
                        legend: {
                            position: "top"
                                },
                        tooltip: {
                            callbacks: {
                                title: function(context) {
                                    return context[0].label;
                                    },

                                label: function(context) {

                                    const index = context.dataIndex;
                                    const product = data[index];

                                    if (context.dataset.label === "Revenue Share") {
                                        return "Revenue: $" +
                                            Number(product.total_revenue).toLocaleString(
                                                "en-US",
                                                { minimumFractionDigits: 2 }
                                            ) +
                                            " (" + product.revenue_percentage + "%)";
                                    }

                                    if (context.dataset.label === "Cumulative Revenue") {
                                        return "Cumulative Revenue: " +
                                            product.cumulative_revenue_percentage + "%";
                                    }

                                    return "Target: 80%";
                                        }
                                    }
                                }
                            },

                    scales: {

                        x: {
                             ticks: {
                                display: false
                            },

                            grid: {
                                display: false
                            }
                            },

                        y: {
                            beginAtZero: true,
                            title: {
                                display: true,
                                text: "Individual Revenue Share (%)"
                            }
                        },

                        y1: {
                            beginAtZero: true,
                            max: 100,
                            position: "right",

                            grid: {
                                drawOnChartArea: false
                            },

                            title: {
                                display: true,
                                text: "Cumulative Revenue (%)"
                            }
                        }

                    }
                }
            }
        );

    } catch (error) {

        console.error(
            "Error loading revenue concentration:",
            error
        );

    }

}

loadRevenueConcentrationChart();


function formatCurrency(value) {

    return new Intl.NumberFormat("en-US", {
        style: "currency",
        currency: "USD",
        notation: "compact",
        maximumFractionDigits: 2
    }).format(value);

}


async function loadProductInsights() {

    try {

        const [
            revenueResponse,
            lifecycleResponse,
            inventoryResponse
        ] = await Promise.all([

            fetch("http://127.0.0.1:5000/api/products/revenue-concentration"),

            fetch("http://127.0.0.1:5000/api/products/lifecycle-performance"),

            fetch("http://127.0.0.1:5000/api/products/inventory-analysis")

        ]);

        if (
            !revenueResponse.ok ||
            !lifecycleResponse.ok ||
            !inventoryResponse.ok
        ) {
            throw new Error("Failed to fetch product insights data.");
        }

        const revenueData = await revenueResponse.json();
        const lifecycleData = await lifecycleResponse.json();
        const inventoryData = await inventoryResponse.json();


        // Insight 1: Revenue Concentration

        const productsFor80 = revenueData.findIndex(
            product => product.cumulative_revenue_percentage >= 80
        ) + 1;


        // Insight 2: Top Performing Product

        const topProduct = revenueData[0];

        const formatCurrency = value =>
            new Intl.NumberFormat("en-US", {
                style: "currency",
                currency: "USD",
                notation: "compact",
                maximumFractionDigits: 2
            }).format(value);


        // Insight 3: Active Products Performance

        const activeProducts = lifecycleData.find(
            item => item.product_status === "Active"
        );

        const activeRevenuePercentage = activeProducts
            ? Number(activeProducts.revenue_percentage).toFixed(2)
            : "0.00";


        // Insight 4: Inventory Alerts

        const stockCounts = inventoryData.reduce(
            (counts, product) => {

                counts[product.stock_status] =
                    (counts[product.stock_status] || 0) + 1;

                return counts;

            },
            {}
        );

        const outOfStock = stockCounts["Out of Stock"] || 0;
        const needsReorder = stockCounts["Needs Reorder"] || 0;


        // Prepare Insights

        const insights = [

            {
                title: "Revenue Concentration",
                value: `${productsFor80} Products`,
                description: "Contribute to at least 80% of total revenue."
            },

            {
                title: "Top Performing Product",
                value: topProduct.product_name,
                description: `${formatCurrency(topProduct.total_revenue)} in revenue, representing ${Number(topProduct.revenue_percentage).toFixed(2)}% of total revenue.`
            },

            {
                title: "Active Products Performance",
                value: `${activeRevenuePercentage}%`,
                description: "Of total product revenue comes from active products."
            },

            {
                title: "Inventory Alerts",
                value: `${outOfStock + needsReorder} Products`,
                description: `${outOfStock} out of stock and ${needsReorder} need replenishment.`
            }

        ];


        // Display Insights

        const container = document.getElementById("productInsights");

        container.innerHTML = insights.map(insight => `
            <div class="report-card">
                <h3>${insight.title}</h3>
                <h2>${insight.value}</h2>
                <p>${insight.description}</p>
            </div>
        `).join("");


    } catch (error) {

        console.error("Error loading product insights:", error);

    }

}

loadProductInsights();
