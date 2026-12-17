
async function loadSalesKPIs() {
    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/sales/kpis"
        );

        if (!response.ok) {
            throw new Error("Failed to fetch sales KPIs");
        }

        const data = await response.json();
        const formatCurrency = value =>
            new Intl.NumberFormat("en-US", {
                style: "currency",
                currency: "USD",
                notation: "compact",
                maximumFractionDigits: 2
            }).format(value);

        document.getElementById("net-revenue").textContent =
            formatCurrency(data.net_revenue);

        document.getElementById("gross-revenue").textContent =
            formatCurrency(data.gross_revenue);

        document.getElementById("discount-rate").textContent =
            `${Number(data.discount_rate).toFixed(2)}%`;

        document.getElementById("total-orders").textContent =
            Number(data.total_orders).toLocaleString("en-US");

    } catch (error) {
        console.error("Error loading sales KPIs:", error);
    }
}

loadSalesKPIs();

async function loadMonthlyRevenueChart() {
    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/sales/monthly-revenue"
        );

        if (!response.ok) {
            throw new Error("Failed to fetch monthly revenue");
        }

        const data = await response.json();

        const labels = data.map(item => item.month);
        const revenues = data.map(item => item.total_revenue);

        const ctx = document
            .getElementById("monthlyRevenueChart")
            .getContext("2d");

        new Chart(ctx, {
            type: "line",

            data: {
                labels: labels,

                datasets: [{
                    label: "Monthly Revenue",
                    data: revenues,
                    borderColor: "#198F87",
                    backgroundColor: "rgba(25, 143, 135, 0.12)",
                    borderWidth: 3,
                    fill: true,
                    tension: 0.35,
                    pointRadius: 4,
                    pointBackgroundColor: "#198F87"
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        display: false
                    }
                },

                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            callback: function(value) {
                                return "$" + value.toLocaleString("en-US");
                            }
                        }
                    }
                }
            }
        });

    } catch (error) {
        console.error("Error loading monthly revenue chart:", error);
    }
}

loadMonthlyRevenueChart();
async function loadCategoryRevenueChart() {
    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/sales/category-revenue"
        );

        if (!response.ok) {
            throw new Error("Failed to fetch category revenue");
        }

        const data = await response.json();

        const labels = data.map(item => item.category_name);
        const revenues = data.map(item => item.total_revenue);

        const ctx = document
            .getElementById("categoryRevenueChart")
            .getContext("2d");

        new Chart(ctx, {
            type: "doughnut",

            data: {
                labels: labels,

                datasets: [{
                    data: revenues,
                    backgroundColor: [
                        "#198F87",
                        "#64D4C5",
                        "#243B52",
                        "#4C78A8",
                        "#F2B880",
                        "#D97B66",
                        "#9B8AC4",
                        "#A8B5C4"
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
                                const value = context.raw;
                                const percentage =
                                    data[context.dataIndex].revenue_percentage;

                                return `${context.label}: $${value.toLocaleString("en-US", {
                                    minimumFractionDigits: 2,
                                    maximumFractionDigits: 2
                                })} (${percentage}%)`;
                            }
                        }
                    }
                }
            }
        });

    } catch (error) {
        console.error("Error loading category revenue chart:", error);
    }
}

loadCategoryRevenueChart();
async function loadCountryRevenueChart() {
    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/sales/country-revenue"
        );

        if (!response.ok) {
            throw new Error("Failed to fetch country revenue");
        }

        const data = await response.json();

        const labels = data.map(item => item.country);
        const revenues = data.map(item => Number(item.total_revenue));

        const ctx = document
            .getElementById("countryRevenueChart")
            .getContext("2d");

        new Chart(ctx, {
            type: "bar",

            data: {
                labels: labels,

                datasets: [{
                    label: "Revenue",
                    data: revenues,
                    backgroundColor: "#198F87",
                    borderRadius: 6,
                    barThickness: 18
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
                                const percentage =
                                    data[context.dataIndex].revenue_percentage;

                                return `$${context.raw.toLocaleString("en-US", {
                                    minimumFractionDigits: 2,
                                    maximumFractionDigits: 2
                                })} (${percentage}%)`;
                            }
                        }
                    }
                },

                scales: {
                    x: {
                        beginAtZero: true,
                        ticks: {
                            callback: function(value) {
                                return "$" + value.toLocaleString("en-US");
                            }
                        }
                    }
                }
            }
        });

    } catch (error) {
        console.error("Error loading country revenue chart:", error);
    }
}
loadCountryRevenueChart();

async function loadDiscountAnalysisChart() {
    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/sales/discount-analysis"
        );

        if (!response.ok) {
            throw new Error("Failed to fetch discount analysis");
        }

        const data = await response.json();

        const labels = data.map(item => item.discount_status);
        const averageOrderValues = data.map(
            item => Number(item.average_order_value)
        );

        const ctx = document
            .getElementById("discountAnalysisChart")
            .getContext("2d");

        new Chart(ctx, {
            type: "bar",

            data: {
                labels: labels,

                datasets: [{
                    label: "Average Order Value",
                    data: averageOrderValues,
                    backgroundColor: [
                        "#A8B5C4",
                        "#198F87"
                    ],
                    borderRadius: 8,
                    barThickness: 65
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
                                const item = data[context.dataIndex];

                                return [
                                    `Average Order Value: $${Number(item.average_order_value).toLocaleString("en-US", {
                                        minimumFractionDigits: 2,
                                        maximumFractionDigits: 2
                                    })}`,
                                    `Total Orders: ${item.total_orders}`,
                                    `Net Revenue: $${Number(item.net_revenue).toLocaleString("en-US", {
                                        minimumFractionDigits: 2,
                                        maximumFractionDigits: 2
                                    })}`
                                ];
                            }
                        }
                    }
                },

                scales: {
                    y: {
                        beginAtZero: true,

                        ticks: {
                            callback: function(value) {
                                return "$" + value.toLocaleString("en-US");
                            }
                        }
                    }
                }
            }
        });

    } catch (error) {
        console.error("Error loading discount analysis chart:", error);
    }
}
loadDiscountAnalysisChart();

async function loadSalesInsights() {
    try {
        const [
            monthlyResponse,
            categoryResponse,
            countryResponse,
            discountResponse
        ] = await Promise.all([
            fetch("http://127.0.0.1:5000/api/sales/monthly-revenue"),
            fetch("http://127.0.0.1:5000/api/sales/category-revenue"),
            fetch("http://127.0.0.1:5000/api/sales/country-revenue"),
            fetch("http://127.0.0.1:5000/api/sales/discount-analysis")
        ]);

        if (
            !monthlyResponse.ok ||
            !categoryResponse.ok ||
            !countryResponse.ok ||
            !discountResponse.ok
        ) {
            throw new Error("Failed to fetch sales insights data");
        }

        const monthlyData = await monthlyResponse.json();
        const categoryData = await categoryResponse.json();
        const countryData = await countryResponse.json();
        const discountData = await discountResponse.json();

        const bestMonth = monthlyData.reduce(
            (best, item) =>
                Number(item.total_revenue) > Number(best.total_revenue)
                    ? item
                    : best
        );

        const topCategory = categoryData[0];
        const topCountry = countryData[0];

        const discounted = discountData.find(
            item => item.discount_status === "Discounted"
        );

        const notDiscounted = discountData.find(
            item => item.discount_status === "Not Discounted"
        );

        const aovDifference =
            ((Number(discounted.average_order_value) /
            Number(notDiscounted.average_order_value)) - 1) * 100;

        const formatCurrency = value =>
            new Intl.NumberFormat("en-US", {
                style: "currency",
                currency: "USD",
                notation: "compact",
                maximumFractionDigits: 2
            }).format(value);

        const insights = [
            {
                title: "Best Performing Month",
                value: bestMonth.month,
                description: `Generated ${formatCurrency(bestMonth.total_revenue)} in revenue.`
            },
            {
                title: "Top Revenue Category",
                value: topCategory.category_name,
                description: `${topCategory.revenue_percentage}% of total revenue (${formatCurrency(topCategory.total_revenue)}).`
            },
            {
                title: "Top Revenue Country",
                value: topCountry.country,
                description: `${topCountry.revenue_percentage}% of total revenue (${formatCurrency(topCountry.total_revenue)}).`
            },
            {
                title: "Average Order Value",
                value: `+${aovDifference.toFixed(2)}%`,
                description: "Higher AOV for discounted orders compared with non-discounted orders."
            }
        ];

        const container = document.getElementById("salesInsights");

        container.innerHTML = insights.map(insight => `
            <div class="report-card">
                <h3>${insight.title}</h3>
                <h2>${insight.value}</h2>
                <p>${insight.description}</p>
            </div>
        `).join("");

    } catch (error) {
        console.error("Error loading sales insights:", error);
    }
}
loadSalesInsights();