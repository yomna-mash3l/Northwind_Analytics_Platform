# Northwind Analytics Platform – Dashboard Plan

## 1. Dashboard Structure

The platform will include a main landing page with navigation to six analytical reports:

1. Executive Overview
2. Sales & Orders Analysis
3. Products & Categories Analysis
4. Customer Analysis
5. Shipping & Operations Analysis
6. Supplier Analysis

## 2. Executive Overview

### KPIs
- Total Revenue
- Total Orders
- Average Order Value
- Total Customers
- Active Customers
- Total Products
- Total Employees
- Total Suppliers

### Charts
- Monthly Revenue Trend
- Revenue by Category
- Top 5 Customers by Revenue
- Shipped vs Unshipped Orders
- Inventory Status Distribution

## 3. Sales & Orders Analysis

### KPIs
- Total Revenue
- Gross Revenue
- Total Discount Amount
- Discount Rate
- Total Orders
- Average Order Value
- Discounted Orders
- Unshipped Orders

### Charts
- Monthly Revenue Trend
- Revenue by Order Value Segment
- Discounted vs Non-Discounted Orders
- Top 10 Orders by Revenue
- Order Value Distribution

## 4. Products & Categories Analysis

### KPIs
- Total Products
- Active Products
- Discontinued Products
- Out-of-Stock Products
- Products Needing Reorder

### Charts
- Revenue by Category
- Top 10 Products by Revenue
- Product Revenue Pareto Analysis
- Inventory Status Distribution
- Sales Quantity vs Current Stock
- Revenue by Discontinued Status

## 5. Customer Analysis

### KPIs
- Total Customers
- Active Customers
- Inactive Customers
- Top 5 Customers Revenue Contribution
- Top 10 Customers Revenue Contribution
- Top 20 Customers Revenue Contribution

### Charts
- Top 10 Customers by Revenue
- Revenue by Country
- Customer Purchase Frequency Segments
- Customer Revenue Contribution
- Orders per Customer Distribution

## 6. Shipping & Operations Analysis

### KPIs
- Total Orders
- Shipped Orders
- Unshipped Orders
- Late Orders
- Late Shipping Rate

### Charts
- Orders by Shipper
- Average Preparation Time by Shipper
- Late Shipping Rate by Shipper
- Employee Revenue Performance
- Employee Late Shipping Rate
- Late Orders by Customer

## 7. Supplier Analysis

### KPIs
- Total Suppliers
- Total Products
- Out-of-Stock Products
- Products Needing Reorder

### Charts
- Top 10 Suppliers by Revenue
- Revenue vs Quantity Sold by Supplier
- Products per Supplier
- Supplier Inventory Status
- Out-of-Stock Products by Supplier
- Products Needing Reorder by Supplier

## 8. Filters

Planned filters will depend on the report:

- Date Range
- Country
- Category
- Supplier
- Employee
- Shipper
- Product Status

## 9. Dynamic Data Integration

The dashboard system must retrieve current data from PostgreSQL through Flask API endpoints.

- Flask will handle database queries and data aggregation.
- APIs will return results in JSON format.
- JavaScript will use API responses to update KPI cards and charts.
- Refreshing a report must retrieve the latest available database information.

## 10. Implementation Phases

1. Dashboard planning and requirements.
2. Reusable analysis functions.
3. Flask backend and database integration.
4. API endpoints development and testing.
5. Frontend development.
6. Dashboard charts and interactive filters.
7. Dynamic data validation and final testing.