# Northwind Analytics Platform

**An End-to-End Business Intelligence & Data Analytics Platform**

## 📌 Project Overview

The Northwind Analytics Platform is an end-to-end business intelligence and data analytics project built using the Northwind PostgreSQL database.

The project transforms raw business data into meaningful insights through database exploration, data quality assessment, data cleaning, exploratory data analysis (EDA), and business performance analysis.

It also provides an integrated web-based dashboard system where users can explore business performance through interactive analytical reports covering sales, products, customers, operations, and suppliers.

A key design principle of this platform is **dynamic data integration**: dashboards retrieve current data from the PostgreSQL database through Flask APIs rather than relying on static analysis results.

## 🎯 Project Objectives

- Connect to a PostgreSQL database using Python.
- Explore the database schema, tables, columns, and relationships.
- Assess data quality and identify potential data issues.
- Clean and prepare data for reliable analysis.
- Perform exploratory data analysis (EDA).
- Calculate business KPIs and extract actionable insights.
- Develop reusable analytical modules for different business domains.
- Build a Flask backend with dedicated API endpoints.
- Develop interactive dashboards and reports.
- Ensure dashboard metrics and visualizations reflect current database data.

## 📊 Analytical Reports

The platform includes six main analytical sections:

1. **Executive Overview:** Key business KPIs and an overview of overall performance.
2. **Sales Analytics:** Revenue trends, sales performance, category contribution, geographical sales distribution, and discount analysis.
3. **Product Analytics:** Product performance, revenue contribution, product lifecycle, and inventory status.
4. **Customer Analytics:** Customer purchasing behavior, geographical distribution, top customers, and revenue concentration.
5. **Operations Analytics:** Order shipping status, preparation time, shipping performance, and shipping company analysis.
6. **Supplier Analytics:** Supplier revenue performance, product portfolios, inventory availability, and stock alerts.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| PostgreSQL | Relational database |
| Psycopg2 | Database connectivity |
| Pandas & NumPy | Data manipulation and analysis |
| Matplotlib & Seaborn | Exploratory data visualization |
| Flask | Backend and REST API development |
| HTML & CSS | Dashboard structure and styling |
| JavaScript | Dynamic frontend functionality |
| Chart.js | Interactive dashboard visualizations |
| Git & GitHub | Version control and project management |

## 🏗️ Project Architecture

The platform follows a layered architecture:

1. **Database Layer:** PostgreSQL database containing the Northwind business data.
2. **Data Processing Layer:** Python-based database connectivity, data exploration, quality assessment, and cleaning.
3. **Analysis Layer:** Reusable Python modules responsible for calculating business KPIs and generating analytical insights.
4. **Backend Layer:** Flask application exposing dedicated API endpoints for each analytical domain.
5. **Presentation Layer:** HTML, CSS, and JavaScript dashboards that consume backend APIs and render interactive visualizations.

## ✅ Implemented Work

### 1. Project Setup & Database Connection

- Created the project structure and Python virtual environment.
- Configured environment variables for database credentials.
- Established a PostgreSQL database connection using Python and Psycopg2.

### 2. Database Exploration

- Retrieved and explored 14 database tables containing 92 columns.
- Identified Primary Key and Foreign Key constraints.
- Explored relationships between database tables.
- Examined table dimensions, column names, and data types.

### 3. Data Quality Assessment

Performed data quality assessments across all 14 tables, including:

- Row Count Assessment.
- Missing Values Assessment.
- Full Row Duplicate Assessment.
- Primary Key Uniqueness Assessment.
- Data Types Assessment.
- Empty Strings and Whitespace Assessment.
- Numeric Values Validation.
- Foreign Key Integrity Assessment.

The findings were documented, and no original database records were modified or deleted during the assessment.

### 4. Data Cleaning & Preparation

- Selected relevant tables and columns for business analysis.
- Handled date columns and prepared analysis-ready datasets.
- Created revenue metrics, including gross revenue, discount amount, and net revenue.
- Derived order preparation and shipping delay metrics.
- Created product inventory status indicators.
- Integrated related datasets to build a consolidated sales details dataset.
- Validated dataset dimensions, duplicate records, and revenue calculations.
- Exported prepared datasets to Parquet files for offline analysis and EDA.

### 5. Exploratory Data Analysis (EDA)

Performed exploratory and business analysis across the platform's analytical domains:

- Executive Overview and business KPIs.
- Sales and Orders Performance.
- Product and Category Performance.
- Inventory Analysis.
- Customer Behavior and Geographical Distribution.
- Shipping and Operations Performance.
- Supplier Performance and Inventory Analysis.

Identified business insights related to revenue trends, top-performing products and customers, inventory risks, discount patterns, and shipping performance.

### 6. Reusable Analysis Modules

Organized business KPI calculations into reusable Python modules under `src/analysis/`.

Implemented and tested six analytical modules:

- `executive.py`
- `sales.py`
- `products.py`
- `customers.py`
- `operations.py`
- `suppliers.py`

Each module contains reusable functions responsible for calculating business metrics and generating analytical results.

All six modules were tested against the previously validated EDA results.

### 7. Flask Backend & API Development

- Developed a Flask backend application.
- Organized API endpoints using Flask Blueprints.
- Implemented dedicated routes for the six analytical domains.
- Integrated the backend with PostgreSQL.
- Developed APIs to retrieve business KPIs, chart data, and analytical insights.
- Enabled dynamic data retrieval so dashboard components reflect current database information.

### 8. Interactive Dashboard Development

Developed a web-based dashboard using HTML, CSS, JavaScript, and Chart.js.

Implemented six dashboard sections:

- Executive Overview.
- Sales Report.
- Products Report.
- Customers Report.
- Operations Report.
- Suppliers Report.

Additional frontend features include:

- Dynamic KPI cards.
- Interactive charts and visualizations.
- Business insights and analytical summaries.
- Customer geographical distribution map.
- Supplier inventory and stock alert tables.
- Responsive dashboard layouts.
- Light and dark display modes.

## 📁 Project Structure

```text
Northwind_Analytics_Platform/
│
├── notebooks/
│
├── src/
│   ├── database/
│   │   ├── connection.py
│   │   ├── exploration.py
│   │   └── data_loader.py
│   │
│   ├── quality/
│   ├── cleaning/
│   │
│   └── analysis/
│       ├── executive.py
│       ├── sales.py
│       ├── products.py
│       ├── customers.py
│       ├── operations.py
│       └── suppliers.py
│
├── backend/
│   ├── app.py
│   └── routes/
│       ├── executive.py
│       ├── sales.py
│       ├── products.py
│       ├── customers.py
│       ├── operations.py
│       └── suppliers.py
│
├── frontend/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   ├── main.js
│   │   ├── sales.js
│   │   ├── products.js
│   │   ├── customers.js
│   │   ├── operations.js
│   │   ├── suppliers.js
│   │   └── theme.js
│   │
│   ├── reports/
│   │   ├── sales.html
│   │   ├── products.html
│   │   ├── customers.html
│   │   ├── operations.html
│   │   └── suppliers.html
│   │
│   ├── vendor/
│   └── index.html
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 🔄 Dynamic Dashboard Integration

A core requirement of the project is ensuring that dashboard components display up-to-date information from the PostgreSQL database.

The platform implements this through Flask APIs:

- The frontend sends requests to the backend.
- Flask retrieves the required data from PostgreSQL.
- Python processes and calculates the requested business metrics.
- The API returns structured results.
- JavaScript dynamically updates KPI cards, charts, tables, and insights.

Prepared Parquet datasets are used for offline analysis and EDA, while the dashboard retrieves its data dynamically from the live database.

This separation ensures that the analytical exploration workflow does not interfere with the dashboard's live data integration.

## 🚀 Running the Project

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Northwind_Analytics_Platform
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv .venv
```

On Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database

- Create a PostgreSQL database.
- Import the Northwind database.
- Configure the database connection credentials in your `.env` file according to the application's connection settings.

### 5. Start the Backend

```bash
python backend/app.py
```

### 6. Launch the Frontend

Open `frontend/index.html` using a local development server, such as VS Code Live Server.

## 📌 Project Status

**Core Platform Implemented**

Implemented components:

- Project setup and environment configuration.
- PostgreSQL database connectivity.
- Database exploration and schema assessment.
- Data quality assessment.
- Data cleaning and preparation.
- Exploratory Data Analysis and business insights.
- Six reusable business analysis modules.
- Flask backend and API endpoints.
- PostgreSQL integration with the backend.
- Six interactive dashboard sections.
- Dynamic KPI cards, charts, tables, and insights.
- Light and dark themes.

## 👩‍💻 Author

Developed as a practical end-to-end Business Intelligence and Data Analytics project.
