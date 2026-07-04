Sprint 2 – Bronze Layer Data Ingestion
Project

Subscription Analytics Platform

Sprint Overview
Sprint Goal

The objective of Sprint 2 is to ingest the raw subscription datasets into the Databricks Lakehouse Bronze layer without modifying the source data.

The Bronze layer stores the data exactly as received from the source system.

No cleansing, deduplication, filtering, or transformation is performed during this sprint.

Business Scenario

CloudStream's billing application exports four CSV files every day.

These files contain:

Customer information
Subscription information
Subscription plans
Payment transactions

The responsibility of the Data Engineering team is to ingest these files into Databricks while preserving every record.

The Bronze layer serves as the permanent copy of the original source data.

Sprint Architecture
Billing System
      │
      ▼
CSV Files
      │
      ▼
Databricks Lakehouse
      │
      ▼
Bronze Layer
      │
      ├── customers
      ├── plans
      ├── subscriptions
      └── payments
Objectives

At the end of Sprint 2:

Databricks workspace configured
Medallion Architecture created
Bronze schema created
Raw datasets uploaded
Bronze Delta tables created
Data successfully validated
Medallion Architecture

The project follows Databricks' Medallion Architecture.

subscription_analytics
│
├── bronze
│
├── silver
│
└── gold
Bronze

Stores raw data.

No modifications are allowed.

Silver

Stores cleaned and validated data.

Implemented in Sprint 3.

Gold

Stores business-ready analytical datasets.

Implemented in later sprints.

Databricks Catalog Structure

The following catalog was created.

subscription_analytics

Schemas created:

bronze

silver

gold

The Bronze tables are stored inside

subscription_analytics.bronze
Bronze Tables

Four tables were created.

Table	Description
customers	Customer master data
plans	Subscription plans
subscriptions	Customer subscriptions
payments	Payment transactions
Why Bronze Layer?

The Bronze layer provides:

Historical storage
Audit capability
Replay capability
Traceability
Source preservation

If a downstream transformation fails, the original source data remains unchanged.

Notebook

Notebook Name

Sprint2_Bronze_Validation
Loading Bronze Tables
Import Spark SQL Functions
from pyspark.sql import functions as F
Explanation

Spark provides hundreds of built-in SQL functions.

Instead of importing each function individually,

from pyspark.sql.functions import col
from pyspark.sql.functions import sum

enterprise projects typically use

import pyspark.sql.functions as F

This keeps the code cleaner and easier to maintain.

Example

F.col("customer_id")

F.sum("amount")

F.avg("amount")
Reading Bronze Tables
customers_df = spark.table("subscription_analytics.bronze.customers")

plans_df = spark.table("subscription_analytics.bronze.plans")

subscriptions_df = spark.table("subscription_analytics.bronze.subscriptions")

payments_df = spark.table("subscription_analytics.bronze.payments")
Why spark.table()?

Since the uploaded CSV files have already been converted into Delta tables, there is no need to read the original CSV files again.

Using

spark.table()

provides several benefits:

Reads Delta tables directly
Faster than repeatedly reading CSV files
Supports ACID transactions
Supports Time Travel
Enterprise standard practice
Displaying Data
display(customers_df)
Purpose

Allows visual inspection of the Bronze data.

Engineers verify:

Columns
Data values
Missing records
Unexpected values

No changes are made.

Inspecting Schema
customers_df.printSchema()

plans_df.printSchema()

subscriptions_df.printSchema()

payments_df.printSchema()

Example

root

 |-- customer_id: bigint

 |-- customer_name: string

 |-- email: string

 |-- city: string

 |-- country: string
Why Verify Schema?

Schema validation confirms

Correct data types
Correct column names
Successful ingestion

Incorrect schemas often cause downstream failures.

Row Count Validation
print(f"Customers      : {customers_df.count()}")

print(f"Plans          : {plans_df.count()}")

print(f"Subscriptions  : {subscriptions_df.count()}")

print(f"Payments       : {payments_df.count()}")

Expected Output

Customers      : 200

Plans          : 5

Subscriptions  : 250

Payments       : 500
Why Count Rows?

One of the first validation checks in enterprise ETL pipelines is record count validation.

The objective is to verify that every source record has been successfully loaded.

Data Profiling
customers_df.describe().show()
Purpose

Provides a quick statistical summary.

Typical output includes

count
mean
minimum
maximum

Although limited, it helps identify obvious anomalies.

Why No Cleaning?

The Bronze layer must preserve the source exactly as received.

The intentionally injected issues remain.

Examples

Customer Data

Duplicate customer ID
Missing city

Subscription Data

Invalid customer ID

Payment Data

Duplicate payment ID
Negative payment amount
Failed payment
Pending payment

These issues are expected.

Cleaning them during Bronze ingestion would make auditing impossible.

Bronze Layer Principles

The Bronze layer should

Preserve raw data
Never overwrite source records
Never remove duplicates
Never fill missing values
Never change business values

Its purpose is storage, not transformation.

Sprint Deliverables
Databricks workspace configured
Medallion Architecture created
Catalog created
Bronze schema created
Four Bronze Delta tables created
Data successfully loaded
Data validated
Bronze notebook completed
Sprint Outcome

At the end of Sprint 2,

the project successfully stores raw subscription data inside the Databricks Bronze layer.

This layer serves as the trusted source for all future transformations.