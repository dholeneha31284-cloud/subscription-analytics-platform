Sprint 6 – dbt on Snowflake
Objective

The objective of this sprint is to learn how modern data engineering teams transform raw data into analytics-ready datasets using dbt (Data Build Tool) on Snowflake.

Unlike traditional ETL tools, dbt focuses only on the Transformation (T) layer. The extraction and loading of data were already completed in previous sprints. In this sprint, dbt was used to organize SQL transformations, manage dependencies, perform automated testing, and generate project documentation.

Architecture
CSV Files
      │
      ▼
Databricks Gold Layer
      │
      ▼
CSV Export
      │
      ▼
Snowflake RAW Schema
      │
      ▼
dbt Sources
      │
      ▼
STAGING Schema
      │
      ▼
ANALYTICS Schema
      │
      ▼
Power BI
Why dbt?

In enterprise projects, raw data should never be consumed directly by reporting tools.

Raw tables usually contain:

Duplicate records
Null values
Inconsistent naming conventions
Technical columns
Incorrect data types
Source system artifacts

Business users require clean, standardized and trusted datasets.

dbt provides a framework to:

Organize SQL transformations
Manage dependencies
Version control SQL
Test data quality
Generate documentation
Build lineage automatically
Project Structure
dbt_subscription/

│
├── dbt_project.yml
│
├── models
│   │
│   ├── sources.yml
│   │
│   ├── staging
│   │      stg_customer.sql
│   │      stg_plan.sql
│   │      stg_subscription.sql
│   │      stg_payment.sql
│   │
│   └── marts
│          dim_customer.sql
│          dim_plan.sql
│          fact_subscription.sql
│          fact_payment.sql
│          kpi_summary.sql
│
├── macros
│      generate_schema_name.sql
│
├── tests
│
├── target
│
└── logs

This organization follows the same layered design used by most enterprise dbt repositories.

Snowflake Schemas

Three logical schemas were used.

RAW

Purpose

Stores data exactly as loaded from source systems.

Contains

DIM_CUSTOMER
DIM_PLAN
FACT_SUBSCRIPTION
FACT_PAYMENT
KPI_SUMMARY

No business transformations are performed here.

STAGING

Purpose

Standardize raw data.

Created by dbt.

Contains

STG_CUSTOMER

STG_PLAN

STG_SUBSCRIPTION

STG_PAYMENT

These are Views.

ANALYTICS

Purpose

Business-ready reporting layer.

Contains

DIM_CUSTOMER

DIM_PLAN

FACT_SUBSCRIPTION

FACT_PAYMENT

KPI_SUMMARY

These are materialized Tables.

Power BI connects to this layer.

dbt Configuration
profiles.yml

Purpose

Stores Snowflake connection details.

Contains

Account
Username
Password
Warehouse
Database
Default schema

dbt uses this file whenever a model is executed.

dbt_project.yml

Purpose

Defines project-wide settings.

Configured

Staging Models

Materialization = View

Schema = STAGING
Mart Models

Materialization = Table

Schema = ANALYTICS

This separates lightweight transformation logic from business reporting models.

Source Configuration

File

models/sources.yml

Purpose

Registers Snowflake tables as dbt Sources.

Example

sources:
  - name: raw
    database: SUBSCRIPTION_DB
    schema: RAW

Models never reference database objects directly.

Instead of

SELECT *

FROM RAW.DIM_CUSTOMER

dbt uses

{{ source('raw','DIM_CUSTOMER') }}

Benefits

Centralized configuration
Easier maintenance
Environment independence
Staging Layer

Purpose

Standardize raw datasets.

Example

stg_customer.sql
SELECT *

FROM {{ source('raw','DIM_CUSTOMER') }}

Current implementation simply exposes cleaned source tables.

In enterprise projects this layer usually performs

Rename columns
Standardize naming
Trim spaces
Cast data types
Handle null values
Convert timestamps
Remove duplicates

The output becomes

STAGING.STG_CUSTOMER
source()

Used for

Reading external tables.

Example

{{ source('raw','DIM_CUSTOMER') }}

Meaning

Read data from

SUBSCRIPTION_DB.RAW.DIM_CUSTOMER
Mart Layer

Purpose

Create reporting datasets.

Example

dim_customer.sql
SELECT *

FROM {{ ref('stg_customer') }}

Notice

ref()

instead of

source()

This tells dbt

"This model depends on another dbt model."

ref()

Purpose

Reference another dbt model.

Example

{{ ref('stg_customer') }}

dbt automatically creates dependency graphs.

Benefits

Correct execution order
Automatic lineage
Safe model renaming
Dependency tracking
Data Flow
RAW.DIM_CUSTOMER

        │

        ▼

STAGING.STG_CUSTOMER

        │

        ▼

ANALYTICS.DIM_CUSTOMER

The same process occurs for

Plans
Subscriptions
Payments
Materializations

Two materializations were used.

View

Used for staging.

Reason

Views always return the latest source data.

Consumes minimal storage.

Table

Used for marts.

Reason

Improves query performance.

Recommended for reporting.

Data Testing

dbt automatically validates data quality.

Tests implemented

not_null

unique

Example

customer_id

plan_id

subscription_id

payment_id

When

dbt test

is executed

dbt generates SQL similar to

SELECT *

FROM ANALYTICS.DIM_CUSTOMER

WHERE customer_id IS NULL;

If rows are returned

Test fails.

Otherwise

PASS.

For uniqueness

dbt generates

SELECT

customer_id,

COUNT(*)

FROM ANALYTICS.DIM_CUSTOMER

GROUP BY customer_id

HAVING COUNT(*) > 1;

No duplicates

PASS

Duplicates

FAIL

Documentation

Command

dbt docs generate

Generates

Model documentation
Source documentation
Tests
Lineage graph

Command

dbt docs serve

Launches a local documentation website.

The lineage graph shows

RAW

↓

STAGING

↓

ANALYTICS

This helps developers understand dependencies and data flow.

Commands Executed
pip install dbt-core dbt-snowflake
dbt init dbt_subscription
dbt debug
dbt run
dbt test
dbt docs generate
dbt docs serve
Industry Best Practices Followed
Layered architecture
Separate RAW, STAGING and ANALYTICS schemas
Source abstraction using source()
Model dependency using ref()
Views for staging
Tables for marts
Automated data quality testing
Auto-generated documentation
Modular SQL development
Version-controlled transformation logic
Sprint Outcome

At the end of this sprint, the project successfully implemented an end-to-end dbt transformation workflow on Snowflake.

Achievements:

Configured dbt with Snowflake.
Created a modular dbt project structure.
Registered Snowflake tables as dbt sources.
Built staging views in the STAGING schema.
Built reporting tables in the ANALYTICS schema.
Added automated data quality tests using unique and not_null.
Generated interactive dbt documentation and lineage.
Established a maintainable transformation layer that can be consumed by Power BI and other analytics tools.
Key Learnings
dbt is not an ETL tool; it focuses on the Transformation (T) after data has been loaded into the warehouse.
source() is used to reference raw, external tables, while ref() is used to reference other dbt models and automatically manage dependencies.
Separating data into RAW → STAGING → ANALYTICS schemas creates a clean, maintainable architecture.
Built-in tests and documentation make dbt a software engineering framework for analytics engineering, not just a SQL execution tool.