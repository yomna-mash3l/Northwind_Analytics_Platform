async function loadOperationsKPIs() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/operations/kpis"
        );

        if (!response.ok) {
            throw new Error("Failed to load operations KPIs");
        }

        const data = await response.json();

        document.getElementById("total-orders").textContent =
            data.total_orders.toLocaleString();

        document.getElementById("shipped-orders").textContent =
            data.shipped_orders.toLocaleString();

        document.getElementById("unshipped-orders").textContent =
            data.unshipped_orders.toLocaleString();

        document.getElementById("late-orders").textContent =
            data.late_orders.toLocaleString();

        document.getElementById("late-shipping-rate").textContent =
            `${data.late_shipping_rate.toFixed(2)}%`;

        document.getElementById("average-preparation-days").textContent =
            `${data.average_preparation_days.toFixed(2)} Days`;

    } catch (error) {

        console.error("Operations KPIs Error:", error);

    }
}


loadOperationsKPIs();


async function loadShippingStatusChart() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/operations/kpis"
        );

        const data = await response.json();

        const ctx = document.getElementById("shippingStatusChart");

        new Chart(ctx, {
            type: "doughnut",

            data: {
                labels: ["Shipped Orders", "Unshipped Orders"],

                datasets: [{
                    data: [
                        data.shipped_orders,
                        data.unshipped_orders
                    ],

                    backgroundColor: [
                        "#243B53",
                        "#B5C5D0"
                    ],

                    borderWidth: 0,
                    hoverOffset: 8
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        position: "right",
                       
                    },

                    tooltip: {
                        callbacks: {
                            label: function(context) {

                                const total = context.dataset.data.reduce(
                                    (sum, value) => sum + value,
                                    0
                                );

                                const percentage = (
                                    context.raw / total * 100
                                ).toFixed(2);

                         return `${context.label}: ${context.raw} (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });

    } catch (error) {

        console.error("Shipping Status Chart Error:", error);
    }
}

loadShippingStatusChart();
async function loadMonthlyShippingPerformance() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/operations/monthly-shipping-performance"
        );

        if (!response.ok) {
            throw new Error("Failed to load monthly shipping performance");
        }

        const data = await response.json();

        const labels = data.map(item => item.month);

        const shippedOrders = data.map(
            item => item.shipped_orders
        );

        const lateOrders = data.map(
            item => item.late_orders
        );

        const lateShippingRate = data.map(
            item => item.late_shipping_rate
        );

        const ctx = document.getElementById("monthlyShippingChart");

        new Chart(ctx, {

            type: "bar",

            data: {

                labels: labels,

                datasets: [

                    {
                        type: "bar",
                        label: "Shipped Orders",
                        data: shippedOrders,
                        backgroundColor: "#486A82",
                        borderRadius: 5,
                        yAxisID: "y"
                    },

                    {
                        type: "bar",
                        label: "Late Orders",
                        data: lateOrders,
                        backgroundColor: "#B5C5D0",
                        borderRadius: 5,
                        yAxisID: "y"
                    },

                    {
                        type: "line",
                        label: "Late Shipping Rate",
                        data: lateShippingRate,
                        borderColor: "#243B53",
                        backgroundColor: "#243B53",
                        borderWidth: 2,
                        tension: 0.3,
                        pointRadius: 3,
                        yAxisID: "y1"
                    }

                ]

            },

            options: {

                responsive: true,
                maintainAspectRatio: false,

                interaction: {
                    mode: "index",
                    intersect: false
                },

                scales: {

                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: "Number of Orders"
                        }
                    },

                    y1: {
                        beginAtZero: true,
                        position: "right",
                        grid: {
                            drawOnChartArea: false
                        },
                        title: {
                            display: true,
                            text: "Late Shipping Rate (%)"
                        },
                        ticks: {
                            callback: value => `${value}%`
                        }
                    }

                },

                plugins: {
                    legend: {
                        position: "bottom"
                    }
                }

            }

        });

    } catch (error) {

        console.error("Monthly Shipping Performance Error:", error);

    }

}
loadMonthlyShippingPerformance();
async function loadShippingCompanyPerformance() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/operations/shipping-company-performance"
        );

        if (!response.ok) {
            throw new Error("Failed to load shipping company performance");
        }

        const data = await response.json();

        const labels = data.map(
            item => item.shipper_name
        );

        const shippedOrders = data.map(
            item => item.shipped_orders
        );

        const lateShippingRate = data.map(
            item => item.late_shipping_rate
        );

        const ctx = document.getElementById("shippingCompanyChart");

        new Chart(ctx, {

            type: "bar",

            data: {

                labels: labels,

                datasets: [

                    {
                        label: "Shipped Orders",
                        data: shippedOrders,
                        backgroundColor: [
                            "#278CBA",
                            "#16A394",
                            "#7895A8"
                        ],
                        borderRadius: 6,
                        barThickness: 35,
                        xAxisID: "x"
                    },

                    {
                        label: "Late Shipping Rate",
                        data: lateShippingRate,
                        backgroundColor: "#F2A541",
                        borderRadius: 6,
                        barThickness: 14,
                        xAxisID: "x1"
                    }

                ]

            },

            options: {

                indexAxis: "y",

                responsive: true,
                maintainAspectRatio: false,

                scales: {

                    x: {
                        beginAtZero: true,
                        position: "bottom",
                        title: {
                            display: true,
                            text: "Shipped Orders"
                        }
                    },

                    x1: {
                        beginAtZero: true,
                        position: "top",
                        grid: {
                            drawOnChartArea: false
                        },
                        title: {
                            display: true,
                            text: "Late Shipping Rate (%)"
                        },
                        ticks: {
                            callback: value => `${value}%`
                        }
                    }

                },

                plugins: {

                    legend: {
                        position: "right",
                       
                    },

                    tooltip: {

                        callbacks: {

                            label: function(context) {

                                const value = context.raw;

                                if (context.datasetIndex === 0) {
                                    return `Shipped Orders: ${value}`;
                                }

                                return `Late Shipping Rate: ${value.toFixed(2)}%`;

                            }

                        }

                    }

                }

            }

        });

    } catch (error) {

        console.error("Shipping Company Performance Error:", error);

    }

}
loadShippingCompanyPerformance();

async function loadPreparationTimeDistribution() {
    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/operations/preparation-time-distribution"
        );

        if (!response.ok) {
            throw new Error("Failed to load preparation time distribution");
        }

        const data = await response.json();

        const labels = data.map(item => item.preparation_range);
        const orders = data.map(item => item.total_orders);

        const ctx = document.getElementById("preparationTimeChart");

        new Chart(ctx, {
            type: "doughnut",
            data: {
                labels: labels,
                datasets: [{
                    label: "Orders",
                    data: orders,
                    backgroundColor: [
                        "#278CBA",
                        "#16A394",
                        "#F2A541",
                        "#E76F51"
                    ],
                    borderColor: "#FFFFFF",
                    borderWidth: 3,
                    hoverOffset: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: "right",
                        
                    },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                const total = context.dataset.data.reduce(
                                    (sum, value) => sum + value, 0
                                );

                                const percentage = (
                                    context.raw / total * 100
                                ).toFixed(2);

                                return `${context.label}: ${context.raw} orders (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });

    } catch (error) {
        console.error(
            "Preparation Time Distribution Error:",
            error
        );
    }
}
loadPreparationTimeDistribution();


async function loadOperationsInsights() {
    try {
        const [
            kpisResponse,
            preparationResponse,
            companyResponse
        ] = await Promise.all([
            fetch("http://127.0.0.1:5000/api/operations/kpis"),
            fetch("http://127.0.0.1:5000/api/operations/preparation-time-distribution"),
            fetch("http://127.0.0.1:5000/api/operations/shipping-company-performance")
        ]);

        if (!kpisResponse.ok || !preparationResponse.ok || !companyResponse.ok) {
            throw new Error("Failed to load operations insights data");
        }

        const kpis = await kpisResponse.json();
        const preparation = await preparationResponse.json();
        const companies = await companyResponse.json();

        const onTimeRate = (
            100 - kpis.late_shipping_rate
        ).toFixed(2);

        const mostCommonPreparation = preparation.reduce(
            (max, item) =>
                item.total_orders > max.total_orders ? item : max
        );

        const bestShippingCompany = companies.reduce(
            (best, company) =>
                company.late_shipping_rate < best.late_shipping_rate
                    ? company
                    : best
        );

        const insights = [
            {
                title: "On-Time Shipping Rate",
                value: `${onTimeRate}%`,
                description: "Of shipped orders were shipped on or before their required date."
            },
            {
                title: "Most Common Preparation Time",
                value: mostCommonPreparation.preparation_range,
                description: `${mostCommonPreparation.total_orders} orders fall within this preparation period.`
            },
            {
                title: "Lowest Late Shipping Rate",
                value: bestShippingCompany.shipper_name,
                description: `${bestShippingCompany.late_shipping_rate.toFixed(2)}% late shipping rate.`
            },
            {
                title: "Unshipped Orders",
                value: kpis.unshipped_orders.toLocaleString(),
                description: "Orders that have not been shipped yet."
            }
        ];

        const container = document.getElementById("operationsInsights");

        container.innerHTML = insights.map(insight => `
            <div class="insight-card">
                <h3>${insight.title}</h3>
                <h2>${insight.value}</h2>
                <p>${insight.description}</p>
            </div>
        `).join("");

    } catch (error) {
        console.error("Operations Insights Error:", error);
    }
}
loadOperationsInsights();