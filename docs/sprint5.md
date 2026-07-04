Sprint 5 – Snowflake Integration
Project: Subscription Analytics Platform
Objective

The objective of Sprint 5 is to move curated Gold layer data generated in Databricks into Snowflake. Instead of connecting Databricks directly to Snowflake, the Gold tables are exported as CSV files and then loaded into Snowflake's RAW schema using Snowsight.

Architecture
Databricks
    │
    ▼
Gold Layer Tables
    │
Export as CSV
    │
    ▼
Local Machine
(data/gold)
    │
Upload Local Files
    │
    ▼
Snowflake RAW Schema
Technology Stack
Component	Technology
Processing	Databricks
Storage	Snowflake
Source Format	CSV
SQL IDE	Snowsight
Warehouse	COMPUTE_WH
Database	SUBSCRIPTION_DB
Schema	RAW
Databricks Gold Tables

The following Gold tables were created in Databricks.

Table
dim_customer
dim_plan
fact_subscription
fact_payment
kpi_summary
Export Gold Tables from Databricks

Each Gold table was exported into CSV format.

Notebook used:

gold_tables = [
    "dim_customer",
    "dim_plan",
    "fact_subscription",
    "fact_payment",
    "kpi_summary"
]

export_path="/Workspace/Users/dholeneha31284@gmail.com/exports"

for table in gold_tables:

    df = spark.table(f"subscription_analytics.gold.{table}")

    pdf=df.toPandas()

    pdf.to_csv(f"{export_path}/{table}.csv",index=False)

    print(f"{table} exported")

Generated files

dim_customer.csv
dim_plan.csv
fact_subscription.csv
fact_payment.csv
kpi_summary.csv
Local Project Structure
subscription-analytics-platform/

│
├── data
│   └── gold
│       ├── dim_customer.csv
│       ├── dim_plan.csv
│       ├── fact_subscription.csv
│       ├── fact_payment.csv
│       └── kpi_summary.csv
│
├── dbt
│
├── snowflake
│
└── README.md
Snowflake Setup

Database

CREATE DATABASE IF NOT EXISTS SUBSCRIPTION_DB;

Schema

CREATE SCHEMA IF NOT EXISTS SUBSCRIPTION_DB.RAW;

Warehouse

COMPUTE_WH

Role

ACCOUNTADMIN
Data Loading Process

The CSV files were uploaded using the Upload Local Files wizard in Snowsight.

Steps performed

Open Snowflake Home.
Click Upload Local Files.
Select one CSV file at a time.
Choose
Database
SUBSCRIPTION_DB
Schema
RAW
Provide the table name.

Snowflake automatically

inferred schema
created table
loaded data

The process was repeated for all five CSV files.

Tables Created
Source CSV	Snowflake Table
dim_customer.csv	DIM_CUSTOMER
dim_plan.csv	DIM_PLAN
fact_subscription.csv	FACT_SUBSCRIPTION
fact_payment.csv	FACT_PAYMENT
kpi_summary.csv	KPI_SUMMARY
Validation

Current Database

SELECT CURRENT_DATABASE();

Current Schema

SELECT CURRENT_SCHEMA();

Display Tables

SHOW TABLES IN SCHEMA SUBSCRIPTION_DB.RAW;

Validate Row Counts

SELECT COUNT(*) FROM SUBSCRIPTION_DB.RAW.DIM_CUSTOMER;

SELECT COUNT(*) FROM SUBSCRIPTION_DB.RAW.DIM_PLAN;

SELECT COUNT(*) FROM SUBSCRIPTION_DB.RAW.FACT_SUBSCRIPTION;

SELECT COUNT(*) FROM SUBSCRIPTION_DB.RAW.FACT_PAYMENT;

SELECT COUNT(*) FROM SUBSCRIPTION_DB.RAW.KPI_SUMMARY;

Sample Data

SELECT *
FROM SUBSCRIPTION_DB.RAW.DIM_CUSTOMER
LIMIT 10;
Final Snowflake Structure
SUBSCRIPTION_DB
│
├── RAW
│     ├── DIM_CUSTOMER
│     ├── DIM_PLAN
│     ├── FACT_SUBSCRIPTION
│     ├── FACT_PAYMENT
│     └── KPI_SUMMARY
│
└── ANALYTICS
Deliverables
Snowflake account configured.
Database (SUBSCRIPTION_DB) created.
RAW schema created.
Five Gold CSV files exported from Databricks.
CSV files uploaded into Snowflake.
RAW tables validated using SQL queries.
Data successfully available for downstream transformations.
Learning Outcomes

By completing this sprint, the following concepts were covered:

Snowflake database and schema creation
Warehouse usage
Data ingestion using Snowsight
Loading local CSV files into Snowflake
Table creation through schema inference
SQL-based data validation
Preparing a RAW layer for dbt transformations