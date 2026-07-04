# Sprint 1 – Project Initialization

## Project

**Subscription Analytics Platform**

---

# Sprint Overview

## Sprint Goal

The objective of Sprint 1 is to establish the project foundation before implementing any data engineering pipelines.

At the end of this sprint, the project will have:

* A Git repository
* A standard project structure
* A Python virtual environment
* Required dependencies
* Sample subscription datasets
* Version-controlled source code

No Databricks, Snowflake, or dbt development is performed in this sprint. Those technologies will be introduced in the following sprints.

---

# Business Scenario

CloudStream is a SaaS company that offers subscription-based services.

Every day, the billing system exports CSV files containing customer, subscription, plan, and payment information.

The analytics platform will later answer business questions such as:

* How many active subscribers do we have?
* What is our Monthly Recurring Revenue (MRR)?
* Which subscription plans generate the highest revenue?
* What is the churn rate?
* How many payments failed?

Since the raw data originates from operational systems, it is expected to contain duplicates, missing values, and inconsistent records.

---

# Repository Structure

```text
subscription-analytics-platform/
│
├── data/
│   └── raw/
│
├── databricks/
│   └── notebooks/
│
├── snowflake/
│   └── sql/
│
├── dbt/
│
├── docs/
│   └── sprint1.md
│
├── scripts/
│
├── tests/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Folder Purpose

### data/raw/

Stores the original CSV files exactly as received from the source system.

No modifications are made to these files.

---

### databricks/

Will contain notebooks for Bronze, Silver, and Gold layer processing in future sprints.

---

### snowflake/

Will contain Snowflake SQL scripts developed in later sprints.

---

### dbt/

Will store dbt models, tests, and documentation in future sprints.

---

### scripts/

Contains Python utility scripts.

Currently it contains:

```
generate_data.py
```

---

### tests/

Reserved for automated tests that will be introduced in later sprints.

---

### docs/

Stores project documentation.

---

# Python Environment

A virtual environment is created to isolate project dependencies.

Command:

```bash
python -m venv .venv
```

Activation (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Dependencies installed:

```bash
pip install pandas faker
```

Requirements file generated:

```bash
pip freeze > requirements.txt
```

---

# Dataset Generation

Instead of downloading data from external sources, realistic sample datasets are generated programmatically.

Advantages include:

* Reproducible data
* No dependency on external files
* Easy regeneration
* Customizable scenarios for testing

Generated datasets:

| Dataset           | Rows |
| ----------------- | ---: |
| customers.csv     |  200 |
| plans.csv         |    5 |
| subscriptions.csv |  250 |
| payments.csv      |  500 |

---

# Code Walkthrough

## Imports

```python
from faker import Faker
import pandas as pd
import random
import os
```

### Faker

Generates realistic sample data such as names, emails, cities, and dates.

Example:

```python
fake.name()
```

Output:

```
Rahul Sharma
```

---

### pandas

Used to create tabular data and export it as CSV files.

Example:

```python
pd.DataFrame(customers)
```

---

### random

Used to generate random customer IDs, plan IDs, payment amounts, and statuses.

---

### os

Creates folders if they do not already exist.

---

# Faker Object

```python
fake = Faker()
```

Creates an instance that generates realistic fake values.

Examples:

```python
fake.name()
fake.email()
fake.city()
fake.date_between()
```

---

# Random Seed

```python
random.seed(42)
```

The seed ensures the same sequence of random values is produced every time the script runs.

Benefits:

* Reproducible datasets
* Consistent testing
* Easier debugging

---

# Create Output Directory

```python
os.makedirs("data/raw", exist_ok=True)
```

Creates the `data/raw` directory if it does not already exist.

`exist_ok=True` prevents an error if the folder is already present.

---

# Customer Dataset

An empty list is initialized:

```python
customers = []
```

A loop generates 200 customer records.

```python
for i in range(1,201):
```

Each record contains:

* customer_id
* customer_name
* email
* city
* country

Example record:

```text
customer_id : 1
customer_name : Rahul Sharma
email : rahul@gmail.com
city : Pune
country : India
```

Each record is appended to the list:

```python
customers.append({...})
```

After the loop completes, the list is converted into a DataFrame and exported:

```python
pd.DataFrame(customers).to_csv(...)
```

---

# Plans Dataset

Plans are created manually because subscription plans are typically master data that changes infrequently.

Available plans:

* Basic
* Standard
* Premium
* Enterprise
* Student

Each plan includes:

* plan_id
* plan_name
* monthly_fee

---

# Subscription Dataset

250 subscriptions are generated.

Each subscription includes:

* subscription_id
* customer_id
* plan_id
* status
* start_date

Status is randomly assigned:

* Active
* Cancelled

Customer and plan IDs are selected randomly from valid ranges.

---

# Payment Dataset

500 payment transactions are generated.

Each payment contains:

* payment_id
* subscription_id
* amount
* payment_status
* payment_date

Payment statuses include:

* Success
* Failed
* Pending

Amounts are selected from the available subscription plan prices.

---

# Intentional Data Quality Issues

To simulate production data, the generated datasets intentionally include quality issues.

## Customer Data

* Duplicate customer ID
* Missing city value

These issues will later be identified and corrected during Silver layer processing.

---

## Subscription Data

An invalid customer ID is introduced.

This simulates a foreign key violation where a subscription references a customer that does not exist.

---

## Payment Data

A negative payment amount represents a refund.

A duplicate payment ID simulates duplicate records received from upstream systems.

---

# Generated Files

Running the following command:

```bash
python scripts/generate_data.py
```

creates:

```text
data/raw/
├── customers.csv
├── plans.csv
├── subscriptions.csv
└── payments.csv
```

These files represent the **raw (Bronze) source data** for the platform.

---

# Sprint Outcome

At the end of Sprint 1:

* Repository initialized
* Project structure created
* Python environment configured
* Dependencies installed
* Sample datasets generated
* Raw data stored in `data/raw`
* Foundation established for Databricks, Snowflake, and dbt implementation

---

# Next Sprint

Sprint 2 focuses on the **Bronze Layer**.

Activities include:

* Creating a Databricks workspace
* Uploading raw CSV files
* Reading CSVs with PySpark
* Creating Bronze Delta tables
* Validating data ingestion

From Sprint 2 onward, the project transitions from project setup to building the actual data engineering pipeline.
