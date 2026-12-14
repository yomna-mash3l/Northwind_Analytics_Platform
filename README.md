# Northwind Analytics Platform

**A Python-Based Business Intelligence & Data Analytics Project**

## 📌 Project Overview

The Northwind Analytics Platform is a business intelligence project built on the Northwind PostgreSQL database.

The project aims to transform raw business data into meaningful insights through database exploration, data quality assessment, data cleaning, exploratory data analysis, and business performance analysis.

It also aims to provide a centralized dashboard system where users can access different analytical reports through a unified web interface.

A key requirement of this project is **dynamic data integration**: dashboards should retrieve the latest available data from the database rather than display outdated, static results.

## 🎯 Project Objectives

- Connect to a PostgreSQL database using Python.
- Explore the database schema, tables, columns, and relationships.
- Assess data quality and identify potential data issues.
- Clean and prepare data for reliable analysis.
- Perform exploratory data analysis (EDA).
- Calculate business KPIs and extract actionable insights.
- Develop specialized analytical reports for different business domains.
- Build a dynamic dashboard system that reflects database updates.

## 📊 Planned Analytical Reports

The platform is planned to include the following reports:

1. **Executive Overview:** Key business KPIs and overall performance insights.
2. **Sales & Orders Analysis:** Revenue trends, order performance, and discount analysis.
3. **Products & Categories Analysis:** Product performance, category contribution, and inventory insights.
4. **Customer Analysis:** Customer purchasing behavior, geographical distribution, and customer segmentation.
5. **Shipping & Operations Analysis:** Shipping performance, shipping delays, and employee performance.
6. **Supplier Analysis:** Supplier product portfolios, sales contribution, and inventory analysis.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| PostgreSQL | Relational database |
| Psycopg2 | Database connectivity |
| Pandas & NumPy | Data manipulation and analysis |
| Matplotlib & Seaborn | Data visualization |
| Flask | Backend and API development |
| HTML, CSS & JavaScript | Frontend and dashboard interface |
| Git & GitHub | Version control and project management |

## 🏗️ Project Architecture

The planned architecture consists of the following layers:

1. **Database Layer:** PostgreSQL database.
2. **Data Processing Layer:** Python-based data extraction, cleaning, and validation.
3. **Analysis Layer:** Reusable Python functions, KPIs, and business insights.
4. **Backend Layer:** Flask application and API endpoints.
5. **Presentation Layer:** HTML, CSS, and JavaScript dashboards and reports.

## ✅ Completed Work

### 1. Project Setup & Database Connection

- Created the project structure and Python virtual environment.
- Configured environment variables for database credentials.
- Established a PostgreSQL database connection using Python and Psycopg2.

### 2. Database Exploration

- Retrieved 14 database tables and 92 columns.
- Identified Primary Key and Foreign Key constraints.
- Explored relationships between database tables.

### 3. Data Quality Assessment

Performed the following assessments across all 14 tables:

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
- Exported the prepared datasets to Parquet files.

### 5. Exploratory Data Analysis (EDA)

Performed business analysis across the six planned analytical domains:

- Executive Overview and business KPIs.
- Sales and Orders Performance.
- Product and Category Performance.
- Inventory Analysis.
- Customer Behavior and Segmentation.
- Shipping and Operations Performance.
- Supplier Performance and Inventory Analysis.

Identified key business insights, including revenue trends, top-performing products and customers, inventory risks, discount patterns, and shipping performance.

### 6. Reusable Analysis Modules

Organized business KPI calculations into reusable Python modules under `src/analysis/`.

Implemented and tested six modules:

- `executive.py`
- `sales.py`
- `products.py`
- `customers.py`
- `operations.py`
- `suppliers.py`

Each module contains reusable functions that accept DataFrames as inputs and return calculated business KPIs.

All six modules were tested against the previously validated EDA results.

## 📁 Project Structure

```text
Northwind_Analytics_Platform/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_quality_assessment.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── 03_exploratory_data_analysis.ipynb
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
│   ├── analysis/
│   │   ├── __init__.py
│   │   ├── executive.py
│   │   ├── sales.py
│   │   ├── products.py
│   │   ├── customers.py
│   │   ├── operations.py
│   │   └── suppliers.py
│   │
│   └── reports/
│
├── backend/
│
├── frontend/
│   ├── css/
│   ├── js/
│   └── reports/
│
├── tests/
├── docs/
│   └── dashboard_plan.md
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 🔄 Dynamic Dashboard Requirement

One of the core requirements is ensuring that dashboards display updated database information.

The planned implementation will use Flask APIs to retrieve current data from PostgreSQL and dynamically update dashboard components.

The prepared Parquet datasets are currently used for offline analysis and EDA. The dashboard implementation will retrieve its data from the live database to avoid displaying outdated analytical results.

## 🚧 Project Status

**In Progress**

**Completed Phases:**

- Project setup and environment configuration.
- PostgreSQL database connection.
- Database schema exploration.
- Data quality assessment.
- Data cleaning and preparation.
- Exploratory Data Analysis and business insights.
- Reusable business analysis modules and KPI functions.

**Current Phase:**

- Analysis layer organization and preparation for backend integration.

**Upcoming Phases:**

- Flask backend development.
- PostgreSQL integration with Flask APIs.
- Dynamic API testing and validation.
- Frontend dashboard development.
- Interactive reports and visualizations.
- End-to-end testing to ensure dashboards reflect database updates.

## 👩‍💻 Author

Developed as a practical Business Intelligence and Data Analytics project.