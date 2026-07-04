# Sprint 4 – Gold Layer (Star Schema & Business Metrics)

## Project

Subscription Analytics Platform

---

# Sprint Overview

## Sprint Goal

The objective of Sprint 4 is to transform the trusted Silver datasets into business-ready Gold datasets using a Star Schema design.

Unlike the Silver layer, which focuses on data quality and cleansing, the Gold layer organizes data into dimensions and fact tables that support reporting, dashboards, and business analytics.

---

# Business Scenario

CloudStream's business users are interested in understanding subscription performance rather than raw operational records.

Typical business questions include:

- How many customers are subscribed?
- Which subscription plans generate the most revenue?
- How many subscriptions are Active or Cancelled?
- How many payments were Successful, Failed, or Pending?
- What is the total subscription revenue?

To answer these questions efficiently, a Star Schema is created.

---

# Medallion Architecture

```
Raw CSV Files
        │
        ▼
Bronze Layer
(Raw Data)
        │
        ▼
Silver Layer
(Clean Data)
        │
        ▼
Gold Layer
(Business Model)
        │
        ▼
Power BI
```

---

# Gold Layer Design

The Gold layer follows a Star Schema.

```
                 fact_payment
                      │
                      │
       ┌──────────────┴──────────────┐
       │                             │
dim_customer                dim_plan
       │                             │
       └──────────────┬──────────────┘
                      │
              fact_subscription
```

---

# Gold Tables

The following Gold tables were created.

```
subscription_analytics

└── gold

      ├── dim_customer

      ├── dim_plan

      ├── fact_subscription

      ├── fact_payment

      └── kpi_summary
```

---

# Notebook

```
Sprint4_01_Gold_Star_Schema
```

---

# Step 1 – Read Silver Tables

The Silver Delta tables are loaded into Spark DataFrames.

```
customers

plans

subscriptions

payments
```

Purpose

- Read trusted datasets
- Prepare for business modeling

---

# Step 2 – Standardize Status Values

Before creating business metrics, subscription and payment status values are standardized.

Examples

Before

```
active
ACTIVE
 Active
```

After

```
Active
```

Purpose

- Remove leading/trailing spaces
- Normalize text case
- Ensure reliable filtering
- Prevent inconsistent KPI calculations

---

# Step 3 – Create Dimension Tables

## Dimension Customer

Source

```
silver.customers
```

Columns

- customer_id
- customer_name
- city
- country

Purpose

Stores descriptive customer attributes.

---

## Dimension Plan

Source

```
silver.plans
```

Columns

- plan_id
- plan_name
- monthly_fee

Purpose

Stores subscription plan information.

---

# Step 4 – Create Fact Tables

## Fact Subscription

Built by joining

```
subscriptions

↓

customers

↓

plans
```

Contains

- subscription_id
- customer_id
- customer_name
- plan_id
- plan_name
- monthly_fee
- status
- start_date

Purpose

Stores subscription business events.

---

## Fact Payment

Built by joining

```
payments

↓

fact_subscription
```

Contains

- payment_id
- subscription_id
- customer_name
- plan_name
- payment_status
- payment_date
- amount

Purpose

Stores payment transactions linked to customers and subscription plans.

---

# Step 5 – KPI Summary

The following business metrics are calculated.

- Total Customers
- Active Subscribers
- Cancelled Subscribers
- Successful Payments
- Total Revenue
- Average Monthly Fee

Purpose

Provide quick business insights for reporting and dashboards.

---

# Business Rules Applied

The following rules were implemented.

| Rule | Purpose |
|-------|----------|
| Trim spaces | Remove leading and trailing spaces |
| Standardize Status | Normalize text using `initcap()` |
| Filter Active subscriptions | Count active customers |
| Filter Successful payments | Calculate revenue |
| Aggregate monthly fees | Calculate average subscription fee |

---

# PySpark Concepts Used

The following PySpark operations were implemented.

- spark.table()
- withColumn()
- trim()
- initcap()
- select()
- join()
- groupBy()
- agg()
- sum()
- avg()
- count()
- saveAsTable()

---

# Output Tables

```
subscription_analytics.gold.dim_customer

subscription_analytics.gold.dim_plan

subscription_analytics.gold.fact_subscription

subscription_analytics.gold.fact_payment

subscription_analytics.gold.kpi_summary
```

---

# Why Star Schema?

The Star Schema provides several advantages.

- Simplifies reporting
- Faster analytical queries
- Supports BI tools
- Reduces repeated joins
- Industry-standard warehouse design

This model is commonly used in Snowflake, Databricks, Microsoft Fabric, Azure Synapse, Amazon Redshift, and other modern analytical platforms.

---

# Sprint Deliverables

At the end of Sprint 4 the following were completed.

- Gold Schema created
- Customer Dimension created
- Plan Dimension created
- Subscription Fact created
- Payment Fact created
- KPI Summary created
- Business-ready analytical model completed

---

# Enterprise Learning

Sprint 4 introduced the following concepts.

- Star Schema
- Dimension Tables
- Fact Tables
- Business KPIs
- Data Modeling
- Analytical Data Warehouse Design
- Business Aggregations
- Gold Layer Design

---

# Sprint Outcome

The Subscription Analytics Platform now contains a complete Medallion Architecture.

```
CSV Files

↓

Bronze

↓

Silver

↓

Gold

↓

Business KPIs

↓

Power BI
```

The Gold layer provides trusted, business-ready datasets that can be consumed directly by reporting and analytics tools.

---

# Next Sprint

Sprint 5 focuses on Snowflake.

Activities include:

- Snowflake Architecture
- Warehouses
- Databases
- Schemas
- Stages
- File Formats
- COPY INTO
- Loading Gold tables into Snowflake
- Comparing Databricks and Snowflake implementations