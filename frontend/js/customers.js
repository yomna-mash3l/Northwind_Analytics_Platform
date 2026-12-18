
async function loadCustomerKPIs() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/customers/kpis"
        );

        if (!response.ok) {
            throw new Error("Failed to load customer KPIs.");
        }

        const data = await response.json();

        document.getElementById("total-customers").textContent =
            data.total_customers.toLocaleString("en-US");

        document.getElementById("active-customers").textContent =
            data.active_customers.toLocaleString("en-US");

        document.getElementById("inactive-customers").textContent =
            data.inactive_customers.toLocaleString("en-US");

        document.getElementById("top-10-contribution").textContent =
            `${data.top_10_revenue_contribution.toFixed(2)}%`;

    } catch (error) {

        console.error("Customer KPIs Error:", error);

    }

}
loadCustomerKPIs();

let customerMap;
async function loadCustomerMap() {

    const mapContainer = document.getElementById("customerMap");

    try {

        // Initialize the world map
        customerMap = L.map("customerMap").setView([25, 10], 2);

        // Add map tiles
        L.tileLayer(
            "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
            {
                attribution: "&copy; OpenStreetMap contributors"
            }
        ).addTo(customerMap);

        // Fetch customer data and country boundaries
        const [customerResponse, geoResponse] = await Promise.all([

            fetch("http://127.0.0.1:5000/api/customers/country-analysis"),

            fetch(
                "https://raw.githubusercontent.com/datasets/geo-countries/master/data/countries.geojson"
            )

        ]);

        if (!customerResponse.ok || !geoResponse.ok) {
            throw new Error("Failed to load map data.");
        }

        const customerData = await customerResponse.json();
        const geoData = await geoResponse.json();

        // Normalize country names
        const countryAliases = {
            "USA": "United States of America",
            "UK": "United Kingdom"
        };

        const customersByCountry = {};

        customerData.forEach(country => {

            const normalizedName =
                countryAliases[country.country] || country.country;

            customersByCountry[normalizedName.toLowerCase()] = country;

        });

        // Get customer count for each country
        const customerCounts = customerData.map(
            country => country.total_customers
        );

        const maxCustomers = Math.max(...customerCounts);

        // Define map colors
        function getCountryColor(count) {

            if (count >= 10) return "#075B55";
            if (count >= 7) return "#198F87";
            if (count >= 4) return "#54B8AA";
            if (count >= 2) return "#9ADBD0";
            if (count >= 1) return "#D2EEE9";

            return "#E8EDF2";
        }

        // Style each country
        function countryStyle(feature) {

            const countryName =
                feature.properties.ADMIN ||
                feature.properties.name;

            const country = customersByCountry[
                countryName.toLowerCase()
            ];

            const count = country
                ? country.total_customers
                : 0;

            return {
                fillColor: getCountryColor(count),
                weight: 0.7,
                opacity: 1,
                color: "#FFFFFF",
                fillOpacity: 0.85
            };
        }

        // Add interactive country boundaries
        L.geoJSON(geoData, {

            style: countryStyle,

            onEachFeature: function (feature, layer) {

                const countryName =
                    feature.properties.ADMIN ||
                    feature.properties.name;

                const country = customersByCountry[
                    countryName.toLowerCase()
                ];

                if (country) {

                    layer.bindTooltip(`
                        <strong>${country.country}</strong><br>
                        Customers: ${country.total_customers}<br>
                        Revenue: $${Number(country.total_revenue).toLocaleString("en-US", {
                            minimumFractionDigits: 2,
                            maximumFractionDigits: 2
                        })}
                    `);

                } else {

                    layer.bindTooltip(`
                        <strong>${countryName}</strong><br>
                        Customers: 0
                    `);

                }

                layer.on({

                    mouseover: function (event) {
                        event.target.setStyle({
                            weight: 2,
                            color: "#263746",
                            fillOpacity: 1
                        });
                    },

                    mouseout: function (event) {
                        event.target.setStyle(
                            countryStyle(feature)
                        );
                    }

                });

            }

        }).addTo(customerMap);
        // Map Legend

        const legend = L.control({ position: "bottomright" });

        legend.onAdd = function () {
            const div = L.DomUtil.create("div", "map-legend");

            const ranges = [
                { color: "#075B55", label: "10+ customers" },
                { color: "#198F87", label: "7–9 customers" },
                { color: "#54B8AA", label: "4–6 customers" },
                { color: "#9ADBD0", label: "2–3 customers" },
                { color: "#D2EEE9", label: "1 customer" },
                { color: "#E8EDF2", label: "0 customers" }
            ];

            div.innerHTML = `
                <h4>Number of Customers</h4>
                ${ranges.map(range => `
                    <div class="legend-item">
                        <span class="legend-color"
                            style="background: ${range.color}">
                        </span>
                        <span>${range.label}</span>
                    </div>
                `).join("")}
            `;

            return div;
        };

        legend.addTo(customerMap);

    } catch (error) {

        console.error("Customer Map Error:", error);

        mapContainer.innerHTML =
            "<p>Unable to load customer map. Please check your connection.</p>";

    }

}

loadCustomerMap();

let topCustomersChart;

async function loadTopCustomers() {

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/api/customers/revenue-analysis"
        );

        if (!response.ok) {
            throw new Error("Failed to load top customers.");
        }

        const data = await response.json();

        const topCustomers = data
            .filter(customer => customer.total_revenue !== null)
            .slice(0, 10);

        const labels = topCustomers.map(
            customer => customer.company_name
        );

        const revenues = topCustomers.map(
            customer => customer.total_revenue
        );
        const revenuePercentages = topCustomers.map(
        customer => customer.revenue_percentage
        );

        const ctx = document
            .getElementById("topCustomersChart")
            .getContext("2d");

        topCustomersChart = new Chart(ctx, {

            type: "bar",

            data: {

                labels: labels,

                datasets: [{
                    label: "Net Revenue ($)",
                    data: revenues,
                    backgroundColor: "#198F87",
                    borderRadius: 6,
                    barThickness: 25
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

                                const index = context.dataIndex;

                                return [
                                    "Revenue: $" +
                                        context.parsed.x.toLocaleString("en-US", {
                                            minimumFractionDigits: 2,
                                            maximumFractionDigits: 2
                                        }),

                                    "Revenue Share: " +
                                        Number(revenuePercentages[index]).toFixed(2) + "%"
                                ];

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

        console.error("Top Customers Error:", error);

    }

}
loadTopCustomers();

let customerRevenueConcentrationChart;

async function loadCustomerRevenueConcentration() {
    try {
        const [kpiResponse, revenueResponse] = await Promise.all([
            fetch("http://127.0.0.1:5000/api/customers/kpis"),
            fetch("http://127.0.0.1:5000/api/customers/revenue-analysis")
        ]);

        if (!kpiResponse.ok || !revenueResponse.ok) {
            throw new Error("Failed to load revenue concentration.");
        }

        const data = await kpiResponse.json();
        const revenueData = await revenueResponse.json();

        const top35Customers = revenueData
            .filter(customer => customer.total_revenue !== null)
            .sort((a, b) => b.total_revenue - a.total_revenue)
            .slice(0, 35);

        const top35Contribution = top35Customers.reduce(
            (sum, customer) => sum + Number(customer.total_revenue),
            0
        );

        const totalRevenue = revenueData.reduce(
            (sum, customer) =>
                sum + Number(customer.total_revenue || 0),
            0
        );

        const labels = [
            "Top 5 Customers",
            "Top 10 Customers",
            "Top 20 Customers",
            "Top 35 Customers"
        ];

        const contributions = [
            data.top_5_revenue_contribution,
            data.top_10_revenue_contribution,
            data.top_20_revenue_contribution,
            (top35Contribution / totalRevenue) * 100
        ];

        const ctx = document
            .getElementById("customerRevenueConcentrationChart")
            .getContext("2d");

        customerRevenueConcentrationChart = new Chart(ctx, {
            type: "bar",
            data: {
                labels: labels,
                datasets: [{
                    label: "Revenue Contribution (%)",
                    data: contributions,
                    backgroundColor: "#198F87",
                    borderRadius: 6,
                    barThickness: 35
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
                                return context.parsed.y.toFixed(2) + "%";
                            }
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100,
                        ticks: {
                            callback: function(value) {
                                return value + "%";
                            }
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });

    } catch (error) {
        console.error("Revenue Concentration Error:", error);
    }
}

loadCustomerRevenueConcentration();


let customerFrequencyChart;

async function loadCustomerFrequency() {
    try {
        const response = await fetch(
            "http://127.0.0.1:5000/api/customers/purchase-frequency"
        );

        if (!response.ok) {
            throw new Error("Failed to load customer frequency.");
        }

        const data = await response.json();

        const labels = data.map(
            item => item.purchase_frequency
        );

        const customerCounts = data.map(
            item => item.customer_count
        );

        const ctx = document
            .getElementById("customerFrequencyChart")
            .getContext("2d");

        customerFrequencyChart = new Chart(ctx, {
            type: "bar",
            data: {
                labels: labels,
                datasets: [{
                    label: "Number of Customers",
                    data: customerCounts,
                    backgroundColor: labels.map(label =>
                    label === "6-10 Orders" ? "#075B55" : "#9ADBD0"
                ),
                    borderRadius: 6,
                    barThickness: 30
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
                                return context.parsed.x + " Customers";
                            }
                        }
                    },
                    afterDatasetsDraw(chart) {

                    const { ctx } = chart;

                    chart.data.datasets.forEach((dataset, datasetIndex) => {

                        const meta = chart.getDatasetMeta(datasetIndex);

                        meta.data.forEach((bar, index) => {

                            const value = dataset.data[index];

                            ctx.save();

                            ctx.fillStyle = "#263746";
                            ctx.font = "600 12px sans-serif";
                            ctx.textAlign = "left";
                            ctx.textBaseline = "middle";

                            ctx.fillText(
                                value,
                                bar.x + 8,
                                bar.y
                            );

                            ctx.restore();

                        });

                    });

                }

                },
                scales: {
                    x: {
                        beginAtZero: true,
                        ticks: {
                            precision: 0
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
        console.error("Customer Frequency Error:", error);
    }
}
loadCustomerFrequency();


async function loadCustomerInsights() {
    const container = document.getElementById("customerInsights");

    try {
        const [kpiResponse, frequencyResponse] = await Promise.all([
            fetch("http://127.0.0.1:5000/api/customers/kpis"),
            fetch("http://127.0.0.1:5000/api/customers/purchase-frequency")
        ]);

        if (!kpiResponse.ok || !frequencyResponse.ok) {
            throw new Error("Failed to load customer insights.");
        }

        const kpiData = await kpiResponse.json();
        const frequencyData = await frequencyResponse.json();

        const activePercentage =
            (kpiData.active_customers / kpiData.total_customers) * 100;

        const frequentBuyers = frequencyData.filter(item =>
            item.purchase_frequency === "16-20 Orders" ||
            item.purchase_frequency === "More than 20 Orders"
        );

        const frequentCustomerCount = frequentBuyers.reduce(
            (sum, item) => sum + item.customer_count, 0
        );

        const frequentRevenueContribution = frequentBuyers.reduce(
            (sum, item) => sum + item.revenue_percentage, 0
        );

        const largestSegment = frequencyData.reduce((max, item) =>
            item.customer_count > max.customer_count ? item : max
        );

        const insights = [
            {
                label: "CUSTOMER ACTIVITY",
                title: "Strong Customer Activity",
                description: `
                    <strong>${activePercentage.toFixed(2)}%</strong> of registered
                    customers have placed at least one order.
                `,
                detail: `${kpiData.active_customers} active customers out of ${kpiData.total_customers}`
            },
            {
                label: "REVENUE CONCENTRATION",
                title: "Key Customer Contribution",
                description: `
                    The top 10 customers generate
                    <strong>${kpiData.top_10_revenue_contribution.toFixed(2)}%</strong>
                    of total revenue.
                `,
                detail: "A significant share of revenue comes from a small customer group."
            },
            {
                label: "REPEAT PURCHASE BEHAVIOR",
                title: "High-Frequency Customers",
                description: `
                    Customers with more than 15 orders contribute
                    <strong>${frequentRevenueContribution.toFixed(2)}%</strong>
                    of total revenue.
                `,
                detail: `${frequentCustomerCount} customers with more than 15 orders`
            },
            {
                label: "PURCHASE FREQUENCY",
                title: "Largest Customer Segment",
                description: `
                    <strong>${largestSegment.customer_percentage.toFixed(2)}%</strong>
                    of active customers placed ${largestSegment.purchase_frequency.toLowerCase()}.
                `,
                detail: `${largestSegment.customer_count} customers in this segment`
            }
        ];

        container.innerHTML = insights.map(insight => `
            <div class="insight-card">
                <span class="insight-label">${insight.label}</span>
                <h3>${insight.title}</h3>
                <p class="insight-description">${insight.description}</p>
                <span class="insight-detail">${insight.detail}</span>
            </div>
        `).join("");

    } catch (error) {
        console.error("Customer Insights Error:", error);
        container.innerHTML =
            "<p>Unable to load customer insights.</p>";
    }
}
loadCustomerInsights();
