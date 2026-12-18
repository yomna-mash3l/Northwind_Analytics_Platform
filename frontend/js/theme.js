// =================================
// Northwind - Theme Controller
// =================================

const themeToggle = document.getElementById("themeToggle");

function applyTheme(theme) {

    document.documentElement.setAttribute("data-theme", theme);

    if (themeToggle) {

        themeToggle.textContent =
            theme === "dark" ? "☀️" : "🌙";

        themeToggle.setAttribute(
            "aria-label",
            theme === "dark"
                ? "Switch to light mode"
                : "Switch to dark mode"
        );
    }
}
// Update Chart.js colors based on current theme
function updateChartsTheme(theme) {

    if (typeof Chart === "undefined") return;

    const isDark = theme === "dark";

    const textColor = isDark ? "#E5E7EB" : "#17263B";
    const mutedColor = isDark ? "#9CA3AF" : "#7A8798";
    const gridColor = isDark ? "#334155" : "#E8EDF2";
    const tooltipBackground = isDark ? "#1E293B" : "#FFFFFF";

    Object.values(Chart.instances).forEach(chart => {

        // Axes
        if (chart.options.scales) {

            Object.values(chart.options.scales).forEach(scale => {

                scale.ticks = {
                    ...scale.ticks,
                    color: mutedColor
                };

                scale.grid = {
                    ...scale.grid,
                    color: gridColor
                };

                if (scale.title) {
                    scale.title.color = textColor;
                }

            });

        }

        // Legend
        // Legend
if (chart.options.plugins?.legend) {
    chart.options.plugins.legend.labels = {
        ...chart.options.plugins.legend.labels,
        color: textColor
    };
}

        // Tooltip
        if (chart.options.plugins?.tooltip) {

            chart.options.plugins.tooltip.backgroundColor =
                tooltipBackground;

            chart.options.plugins.tooltip.titleColor = textColor;
            chart.options.plugins.tooltip.bodyColor = textColor;
            chart.options.plugins.tooltip.borderColor = gridColor;
            chart.options.plugins.tooltip.borderWidth = 1;

        }

        chart.update();

    });
}

// Load saved theme
const savedTheme = localStorage.getItem("northwind-theme") || "light";

applyTheme(savedTheme);
updateChartsTheme(savedTheme);

// Toggle theme
if (themeToggle) {

    themeToggle.addEventListener("click", () => {

        const currentTheme =
            document.documentElement.getAttribute("data-theme");

        const newTheme =
            currentTheme === "dark" ? "light" : "dark";

        localStorage.setItem("northwind-theme", newTheme);

        applyTheme(newTheme);
        updateChartsTheme(newTheme);
    });

}