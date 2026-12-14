# Northwind Analytics Platform

**A Python-Based Business Intelligence & Data Analytics Project**

## 📌 Project Overview

The Northwind Analytics Platform is a business intelligence project built on the Northwind PostgreSQL database.

The project aims to transform raw business data into meaningful insights through data exploration, data quality assessment, data cleaning, exploratory data analysis, and business performance analysis.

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
5. **Shipping & Operations Analysis:** Shipping performance, delivery delays, and employee performance.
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
3. **Analysis Layer:** SQL queries, Pandas, KPIs, and business insights.
4. **Backend Layer:** Flask application and API endpoints.
5. **Presentation Layer:** HTML, CSS, and JavaScript dashboards and reports.

## ✅ Completed Work

### Database Exploration
- Retrieved 14 database tables and 92 columns.
- Identified Primary Key and Foreign Key constraints.
- Explored relationships between database tables.

### Data Quality Assessment

Performed the following assessments:
- Row Count Assessment.
- Missing Values Assessment.
- Full Row Duplicate Assessment.
- Primary Key Uniqueness Assessment.
- Data Types Assessment.
- Empty Strings and Whitespace Assessment.
- Numeric Values Validation.
- Foreign Key Integrity Assessment.

The assessment identified potential data quality issues and documented the findings without modifying the original database.

### Core Tables Selection

Selected seven core tables for the primary business analysis:

- `orders`
- `order_details`
- `products`
- `categories`
- `customers`
- `employees`
- `shippers`

Additional tables may be incorporated when required by specific analytical questions.

## 📁 Project Structure

```text
Northwind_Analytics_Platform/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 02_data_quality_assessment.ipynb
│
├── src/
│   ├── database/
│   ├── cleaning/
│   ├── analysis/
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
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 🔄 Dynamic Dashboard Requirement

One of the core requirements is ensuring that dashboards display updated database information.

The planned implementation will use Flask APIs to retrieve current data from PostgreSQL and dynamically update dashboard components, preventing users from viewing outdated results.

## 🚧 Project Status

**In Progress**

The project has successfully completed its initial setup, database connection, database exploration, and data quality assessment phases.

**Completed:**
- Project structure and environment setup.
- PostgreSQL database connection using Python.
- Database schema exploration, including tables, columns, and relationships.
- Data quality assessment across all 14 database tables.

**Current Phase:**
- Data cleaning preparation and implementation.

**Upcoming Phases:**
- Exploratory Data Analysis (EDA).
- Business KPI development and insights extraction.
- Flask backend and API development.
- Dynamic dashboard implementation.

## 👩‍💻 Author

Developed as a practical Business Intelligence and Data Analytics project.