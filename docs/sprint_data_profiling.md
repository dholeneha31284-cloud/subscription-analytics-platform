# Sprint 2.1 – Generic Data Profiling Framework

## Project

Subscription Analytics Platform

---

# Sprint Overview

## Sprint Goal

The objective of this sprint is to build a reusable Generic Data Profiling Framework that can analyze any dataset before ETL development begins.

Rather than immediately cleaning or transforming data, the first responsibility of a Data Engineer is to understand the incoming dataset.

This notebook provides an automated way to inspect data quality, discover schema, and generate basic profiling statistics.

---

# Business Scenario

CloudStream receives daily CSV files from multiple source systems.

The structure and quality of incoming datasets may change over time.

Examples include:

- New columns added
- Existing columns removed
- Missing values
- Duplicate records
- Incorrect data types

Before implementing business rules, the Data Engineering team profiles every incoming dataset to understand its structure and identify potential quality issues.

---

# Why Data Profiling?

Data profiling is the first activity performed after data ingestion.

It helps answer important questions such as:

- What tables are available?
- How many rows are present?
- How many columns exist?
- What are the column names?
- What are the data types?
- Are there NULL values?
- Are duplicate records present?
- What does the data look like?

Without profiling, engineers risk making incorrect assumptions about the incoming data.

---

# Objectives

At the end of this sprint, the framework should be able to:

- Automatically discover all Bronze tables
- Profile every table
- Display schema information
- Display sample records
- Generate summary statistics
- Calculate NULL counts
- Identify duplicate rows
- Produce an overall profiling summary

The framework should work without changing any business logic.

---

# Notebook

```
Sprint2_01_Generic_Data_Profiler
```

---

# Framework Workflow

```
Discover Bronze Tables
        │
        ▼
Read Table
        │
        ▼
Dataset Information
        │
        ▼
Schema Discovery
        │
        ▼
Sample Records
        │
        ▼
Summary Statistics
        │
        ▼
NULL Analysis
        │
        ▼
Duplicate Analysis
        │
        ▼
Profiling Summary
```

---

# Implementation

## Step 1

Automatically discover all tables inside the Bronze schema.

This eliminates the need to hardcode table names.

---

## Step 2

Loop through every discovered table.

Each table is profiled independently.

---

## Step 3

For every table, collect:

- Row count
- Column count
- Column names
- Schema
- Sample records

---

## Step 4

Generate descriptive statistics.

Examples include:

- Count
- Mean
- Minimum
- Maximum
- Standard Deviation

---

## Step 5

Calculate NULL values for every column.

The implementation is generic and does not require predefined column names.

---

## Step 6

Calculate duplicate rows.

This provides an initial indication of potential data quality issues.

---

## Step 7

Generate a profiling summary for all tables.

The summary includes:

- Table Name
- Number of Rows
- Number of Columns
- Duplicate Row Count

---

# Design Principles

The framework was designed with the following principles:

### Generic

No table names are hardcoded.

---

### Reusable

Can be copied into any future project.

---

### Scalable

Automatically profiles newly added Bronze tables.

---

### Read Only

The framework never modifies source data.

---

### Independent

Business rules are intentionally excluded.

---

# Why Not Apply Business Rules?

At this stage, the objective is to understand the data—not transform it.

Examples of business rules such as:

- Remove duplicate customers
- Replace missing city values
- Validate customer IDs

belong to the Silver transformation layer.

Separating profiling from transformation improves maintainability and keeps responsibilities clear.

---

# Benefits

The framework provides:

- Faster onboarding for new datasets
- Better understanding of source systems
- Early detection of data quality issues
- Reduced development effort
- Reusable code across projects

---

# Deliverables

The following notebook was developed:

```
Sprint2_01_Generic_Data_Profiler
```

Capabilities include:

- Automatic table discovery
- Schema discovery
- Dataset statistics
- NULL analysis
- Duplicate analysis
- Profiling summary

---

# Enterprise Learning

This sprint introduced several important Data Engineering concepts:

- Schema Discovery
- Metadata Exploration
- Generic Framework Development
- Data Profiling
- Data Quality Assessment
- Reusable Utility Design
- Dynamic Table Discovery

---

# Outcome

The Generic Data Profiling Framework serves as the first step of every data engineering pipeline.

Before implementing ETL logic, engineers can quickly understand any incoming dataset and identify potential quality issues without modifying the source data.

This framework is reusable across multiple domains, including Retail, Healthcare, Banking, Insurance, IoT, CDC, and Streaming projects.