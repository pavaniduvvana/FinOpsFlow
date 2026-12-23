# FinOpsFlow – Cloud Cost Intelligence & Unit Economics Engine

## Project Overview

FinOpsFlow is a cloud cost analysis project designed to process billing data, standardize cost records, store data in DuckDB, and calculate cloud cost metrics based on business usage.

The project helps organizations understand cloud expenditure, identify service-wise and region-wise costs, track daily spending patterns, and measure cloud cost efficiency using business usage metrics.

## Objectives

- Process cloud billing data from CSV files.
- Validate billing records before processing.
- Standardize billing information using FOCUS-style column mapping.
- Store and query billing data using DuckDB.
- Integrate business usage data such as active users and API calls.
- Calculate cloud cost per active-user day and per API call.
- Analyze total, service-wise, region-wise, and daily cloud expenditure.
- Identify changes in cloud spending over time.

## Technology Stack

- Python
- Pandas
- DuckDB
- PyArrow
- SQL
- Pytest
- Git and GitHub

## Implemented Features

1. **Billing Data Ingestion**
   - Reads billing records from CSV files using Pandas.

2. **Billing Data Validation**
   - Checks required columns.
   - Validates dates and numeric fields.
   - Rejects negative cost and usage values.
   - Checks for empty service and region names.

3. **Billing Data Standardization**
   - Maps raw billing columns to FOCUS-style standardized column names.

4. **DuckDB Database Integration**
   - Creates billing and usage tables.
   - Loads standardized billing and business usage data.

5. **Transaction-Safe Billing Data Loading**
   - Uses database transactions when replacing billing records.
   - Automatically rolls back changes if insertion fails.
   - Preserves existing billing records when an import fails.

6. **Cloud Cost Analysis**
   - Calculates total cloud expenditure.
   - Performs service-wise cost analysis.
   - Performs region-wise cost analysis.

7. **Daily Cloud Expenditure Analysis**
   - Calculates total cloud cost for each billing date.
   - Groups multiple billing records by date.
   - Displays daily expenditure in chronological order.

8. **Cloud Cost Trend Analysis**
   - Compares daily spending with the previous available billing date.
   - Identifies cost increases and decreases.
   - Calculates the difference in daily expenditure.

9. **Unit Economics Calculation**
   - Calculates cost per active-user day.
   - Calculates cost per API call.
   - Connects cloud expenditure with business usage metrics.

10. **Automated Testing**
    - Tests billing data ingestion and validation.
    - Tests missing columns and invalid dates.
    - Tests billing data standardization.
    - Tests database transaction rollback.
    - Tests region-wise and daily cost analysis.
    - Tests cloud cost trend analysis.
    - Tests unit economics calculations.

## Project Structure

```text
FinOpsFlow/
│
├── data/
│   └── sample/
│       ├── sample_billing.csv
│       ├── standardized_billing.csv
│       └── sample_usage.csv
│
├── src/
│   ├── ingestion/
│   │   └── load_billing_data.py
│   │
│   ├── standardization/
│   │   └── standardize_billing_data.py
│   │
│   └── database/
│       └── db_manager.py
│
├── tests/
│   ├── test_billing_data.py
│   ├── test_standardization.py
│   ├── test_unit_economics.py
│   ├── test_region_cost.py
│   ├── test_database_loading.py
│   ├── test_daily_cost.py
│   └── test_cost_trend.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pavaniduvvana/FinOpsFlow.git
cd FinOpsFlow
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## How to Run the Project

### 1. Load and Validate Billing Data

```bash
python -m src.ingestion.load_billing_data
```

### 2. Standardize Billing Data

```bash
python -m src.standardization.standardize_billing_data
```

### 3. Run Database Integration and Cost Analysis

```bash
python -m src.database.db_manager
```

### 4. Run Automated Tests

```bash
python -m pytest -v
```

## Sample Analysis Results

The current implementation uses synthetic sample billing and business usage data.

| Metric | Result |
|---|---:|
| Total Cloud Expenditure | 2,200 |
| EC2 Expenditure | 1,200 |
| RDS Expenditure | 600 |
| Lambda Expenditure | 250 |
| S3 Expenditure | 150 |
| ap-south-1 Expenditure | 1,450 |
| us-east-1 Expenditure | 750 |
| Total Active-User Days | 700 |
| Total API Calls | 35,000 |
| Cost Per Active-User Day | 3.142857 |
| Cost Per API Call | 0.062857 |

The daily cost trend analysis also compares spending between consecutive available billing dates and shows the amount of increase or decrease.

*Note: Results are based on sample data. Currency is not specified. Active-user days represent the sum of daily active users, not necessarily unique users.*

## Testing

Automated tests cover:

- Billing data ingestion.
- Missing required columns.
- Invalid date validation.
- Negative cost and usage validation.
- Empty service and region validation.
- Billing data standardization.
- Region-wise cloud cost analysis.
- Daily cloud expenditure analysis.
- Cloud cost trend analysis.
- Unit economics calculations.
- Database transaction rollback.

**Latest verified test result: 13 tests passed.**

## Current Development Status

The project is currently under development.

The existing implementation uses synthetic sample billing and business usage data. It provides a working foundation for cloud cost analysis, spending trend analysis, and unit economics calculations.

### Planned Enhancements

- Expanded FOCUS specification compliance.
- AWS and Azure billing data integration.
- dbt-based data transformations.
- Cloud cost anomaly detection.
- Interactive cost analysis dashboard.
- Automated alerts for unusual cloud expenditure.

## Project Goal

To develop a cloud cost intelligence system that helps organizations analyze cloud spending, connect infrastructure costs with business usage, identify spending patterns, and improve overall cost efficiency.