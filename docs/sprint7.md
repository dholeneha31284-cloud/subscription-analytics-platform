Sprint 7 – CI/CD using GitHub Actions
Project

Subscription Analytics Platform

Sprint Objective

The objective of this sprint was to automate the execution of the dbt project using GitHub Actions. Instead of manually running dbt commands after every code change, a Continuous Integration (CI) pipeline was implemented to automatically validate the project whenever code is pushed to the GitHub repository.

By the end of this sprint, the repository is capable of automatically validating dbt models, executing transformations, and running data quality tests without manual intervention.

Why CI/CD?

Before implementing CI/CD, every modification to the dbt project required manual execution of commands.

Typical workflow before automation:

Modify dbt Model
        │
        ▼
dbt debug
        │
        ▼
dbt run
        │
        ▼
dbt test
        │
        ▼
Push to GitHub

This approach has several disadvantages:

Developers may forget to execute tests.
Invalid SQL can be committed.
Broken transformations may reach production.
No automatic validation exists for the repository.

To eliminate these issues, GitHub Actions was introduced.

Continuous Integration Workflow

After implementing GitHub Actions, the workflow became:

Developer
      │
      ▼
git push
      │
      ▼
GitHub Repository
      │
      ▼
GitHub Actions
      │
      ├── Checkout Repository
      ├── Setup Python
      ├── Install dbt
      ├── Create profiles.yml
      ├── dbt debug
      ├── dbt run
      ├── dbt test
      └── Success / Failure

Now the developer only needs to push the code.

Everything else is performed automatically.

Repository Structure

The following directory was added to the project.

subscription-analytics-platform
│
├── .github
│     └── workflows
│            └── dbt-ci.yml
│
├── dbt_subscription
├── data
├── scripts
├── docs
└── README.md

The .github/workflows directory stores GitHub Actions workflow definitions.

GitHub Repository

The local project was published to GitHub.

This provides:

Version control
Collaboration
Continuous Integration
Workflow automation

Repository workflow:

Local Development
        │
        ▼
Git Commit
        │
        ▼
Git Push
        │
        ▼
GitHub Repository
Secure Credential Management

Database credentials should never be stored inside source code.

Instead of hardcoding Snowflake credentials inside profiles.yml, GitHub Repository Secrets were created.

Repository secrets created:

Secret Name	Purpose
SNOWFLAKE_ACCOUNT	Snowflake Account
SNOWFLAKE_USER	Snowflake Username
SNOWFLAKE_PASSWORD	Snowflake Password
SNOWFLAKE_ROLE	Snowflake Role
SNOWFLAKE_WAREHOUSE	Compute Warehouse
SNOWFLAKE_DATABASE	Target Database
SNOWFLAKE_SCHEMA	Target Schema

These values are encrypted by GitHub and injected into the workflow during execution.

Updating dbt profiles.yml

The original profile contained hardcoded credentials.

Example:

password: mypassword

The profile was updated to use environment variables.

password: "{{ env_var('SNOWFLAKE_PASSWORD') }}"

Benefits:

Secure
Reusable
Environment independent
Enterprise standard

The same dbt project now works on both the local machine and GitHub Actions without changing the SQL models.

GitHub Actions Workflow

A workflow file named:

.github/workflows/dbt-ci.yml

was created.

This workflow executes automatically whenever:

Code is pushed to the main branch.
A Pull Request is created against main.
Workflow Execution Steps
Step 1 – Checkout Repository

The latest version of the repository is downloaded into the GitHub Actions runner.

actions/checkout

Purpose:

Download source code
Prepare working directory
Step 2 – Setup Python

A clean Linux virtual machine is created.

Python is installed automatically.

Purpose:

Prepare execution environment
Install required packages
Step 3 – Install dbt

The workflow installs:

dbt-core
dbt-snowflake

Purpose:

Enable execution of dbt models
Enable Snowflake connectivity
Step 4 – Create profiles.yml

GitHub runners do not contain local dbt configuration.

During workflow execution, profiles.yml is automatically created using GitHub Secrets.

Purpose:

Configure dbt connection
Authenticate with Snowflake
Avoid storing credentials in Git
Step 5 – dbt debug

The workflow validates:

Snowflake account
Username
Password
Warehouse
Database
Schema

If any configuration is incorrect, the workflow stops immediately.

Step 6 – dbt run

All dbt models are executed.

Execution order:

Sources
      │
      ▼
Staging Models
      │
      ▼
Mart Models

The transformations create the final analytical tables inside Snowflake.

Step 7 – dbt test

After model execution, data quality tests are automatically executed.

Tests implemented:

Unique
Not Null

Results:

PASS = 8
FAIL = 0

Any failed test causes the workflow to fail.

Workflow Trigger

Whenever a developer executes:

git push

GitHub automatically performs:

git push
      │
      ▼
GitHub Actions
      │
      ▼
Install Python
      │
      ▼
Install dbt
      │
      ▼
Create profiles.yml
      │
      ▼
dbt debug
      │
      ▼
dbt run
      │
      ▼
dbt test
      │
      ▼
Pipeline Status

No manual execution is required.

Pipeline Result

The GitHub Actions workflow completed successfully.

Pipeline Status:

Success

Execution Time:

~53 Seconds

The workflow automatically validated the entire dbt project.

Benefits of CI/CD

Implementing CI/CD provides several advantages:

Automatic validation of every code change.
Early detection of SQL errors.
Automated execution of dbt transformations.
Automated execution of data quality tests.
Secure handling of credentials.
Standardized deployment process.
Improved collaboration among developers.
Increased reliability of analytics pipelines.
Enterprise Architecture
                    Developer
                        │
                  Modify dbt Models
                        │
                     git push
                        │
                        ▼
                GitHub Repository
                        │
                        ▼
               GitHub Actions (CI)
                        │
        ┌───────────────┼────────────────┐
        │               │                │
        ▼               ▼                ▼
 Install Python    Install dbt    Create profiles.yml
                        │
                        ▼
                  dbt debug
                        │
                        ▼
                   dbt run
                        │
                        ▼
                  dbt test
                        │
            ┌───────────┴───────────┐
            │                       │
            ▼                       ▼
      Success ✅               Failure ❌
Sprint Deliverables
GitHub repository created.
GitHub Actions workflow implemented.
Repository secrets configured.
Secure profiles.yml using environment variables.
Automated dbt execution.
Automated data quality testing.
Successful CI/CD pipeline execution.
Technologies Used
Git
GitHub
GitHub Actions
Python
dbt Core
dbt Snowflake Adapter
Snowflake
SQL
YAML
Key Learning Outcomes

By completing this sprint, the following concepts were learned:

GitHub repository management.
Continuous Integration (CI).
GitHub Actions workflow development.
Secure credential management using GitHub Secrets.
Environment variable configuration.
Automated dbt execution.
Automated data quality validation.
Enterprise CI/CD practices for analytics engineering.
Sprint Summary

In this sprint, a complete Continuous Integration pipeline was implemented using GitHub Actions. The workflow automatically provisions a clean execution environment, installs dbt, securely connects to Snowflake using GitHub Secrets, executes all dbt models, validates data quality through automated tests, and reports the pipeline status. This automation eliminates manual validation steps and demonstrates a modern enterprise approach to analytics engineering and data pipeline development.