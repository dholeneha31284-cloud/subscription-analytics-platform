# Sprint 3 – Silver Layer Data Transformation

## Project

Subscription Analytics Platform

---

# Sprint Overview

## Sprint Goal

The objective of Sprint 3 is to transform the raw Bronze data into clean, standardized, and trusted Silver datasets.

Unlike the Bronze layer, which preserves the source data exactly as received, the Silver layer applies business rules and data quality checks to produce reliable datasets for downstream analytics.

---

# Business Scenario

The Bronze layer contains raw subscription data received from the billing system.

The source data contains several quality issues including:

- Duplicate customer records
- Missing city values
- Mixed-case email addresses
- Invalid customer references
- Duplicate payment records

These issues must be resolved before creating analytical datasets.

---

# Sprint Architecture

```
Bronze Layer
      │
      ▼
Data Validation
      │
      ▼
Business Rules
      │
      ▼
Data Cleaning
      │
      ▼
Silver Layer
```

---

# Sprint Objectives

The Silver layer should:

- Remove duplicate records
- Handle missing values
- Standardize text values
- Validate referential integrity
- Create trusted datasets
- Store cleaned data as Delta Tables

---

# Source Tables

```
subscription_analytics

└── bronze

      ├── customers
      ├── plans
      ├── subscriptions
      └── payments
```

---

# Target Tables

```
subscription_analytics

└── silver

      ├── customers
      ├── plans
      ├── subscriptions
      └── payments
```

---

# Notebook

```
Sprint3_01_Silver_Transformation
```

---

# Transformation Workflow

```
Read Bronze Tables
        │
        ▼
Customer Cleaning
        │
        ▼
Subscription Validation
        │
        ▼
Payment Cleaning
        │
        ▼
Write Silver Tables
```

---

# Step 1 – Read Bronze Tables

The Bronze Delta tables are loaded using Spark.

```python
spark.table()
```

Purpose:

- Read Delta tables
- Preserve Bronze layer
- Create DataFrames for transformation

---

# Step 2 – Customer Transformation

## Remove Duplicate Customers

Duplicate customer records are removed using

```python
dropDuplicates(["customer_id"])
```

Purpose

Ensure each customer appears only once.

---

## Handle Missing City Values

Missing city values are replaced with

```
Unknown
```

using

```python
fillna()
```

Purpose

Improve reporting consistency and avoid NULL values in downstream analytics.

---

## Standardize Email Addresses

Email addresses are converted to lowercase using

```python
lower()
```

Purpose

Ensure consistent formatting.

Example

Before

```
Rahul@GMAIL.COM
```

After

```
rahul@gmail.com
```

---

# Step 3 – Subscription Validation

Subscriptions are validated against the customer table.

Implementation

```
Inner Join
```

Purpose

Remove subscriptions referencing customers that do not exist.

This enforces referential integrity between the Customer and Subscription datasets.

---

# Step 4 – Plan Validation

Subscriptions are validated against the Plan table.

Purpose

Ensure every subscription references a valid subscription plan.

Invalid subscriptions are excluded from the Silver layer.

---

# Step 5 – Payment Cleaning

Duplicate payment records are removed using

```python
dropDuplicates(["payment_id"])
```

Purpose

Prevent duplicate financial transactions from appearing in business reports.

---

# Business Rules

The following rules were implemented.

| Rule | Action |
|-------|--------|
| Duplicate Customers | Remove |
| Missing City | Replace with "Unknown" |
| Email Format | Convert to lowercase |
| Invalid Customer ID | Remove subscription |
| Invalid Plan ID | Remove subscription |
| Duplicate Payment ID | Remove duplicate |

---

# Rules Not Applied

The following records remain unchanged because they represent valid business events.

| Data | Reason |
|------|--------|
| Failed Payments | Business Event |
| Pending Payments | Business Event |
| Negative Payments | Refunds |

These records are intentionally preserved.

---

# Writing Silver Tables

The cleaned DataFrames are written as Delta tables.

```
subscription_analytics.silver
```

using

```python
saveAsTable()
```

Overwrite mode is used so the Silver layer always contains the latest trusted version of the dataset.

---

# Validation

After writing the Silver tables, row counts are verified.

Typical observations include:

- Customer count decreases due to duplicate removal.
- Subscription count decreases after removing invalid references.
- Payment count decreases after removing duplicate payments.

These reductions are expected and indicate successful data cleansing.

---

# Silver Layer Principles

The Silver layer should:

- Contain trusted data
- Apply business rules
- Standardize values
- Preserve referential integrity
- Improve data quality
- Support downstream analytics

---

# Deliverables

The following notebook was developed.

```
Sprint3_01_Silver_Transformation
```

Output tables:

```
subscription_analytics

└── silver

      ├── customers
      ├── plans
      ├── subscriptions
      └── payments
```

---

# Enterprise Learning

Sprint 3 introduced several core PySpark concepts.

- Spark DataFrames
- dropDuplicates()
- fillna()
- withColumn()
- lower()
- join()
- Inner Join
- saveAsTable()
- Delta Table Overwrite

These transformations represent common data quality operations used in enterprise ETL pipelines.

---

# Sprint Outcome

The Bronze data has been successfully transformed into trusted Silver datasets.

The Silver layer now provides clean, standardized, and validated data suitable for business analytics.

---

# Next Sprint

Sprint 4 focuses on the Gold Layer.

Activities include:

- Build dimension tables
- Build fact tables
- Calculate Monthly Recurring Revenue (MRR)
- Calculate Active Subscribers
- Calculate Revenue by Plan
- Prepare business-ready datasets for reporting