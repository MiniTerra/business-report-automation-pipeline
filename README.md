# Business Report Automation Pipeline

A Python ETL (Extract, Transform, Load) project that automatically processes sales CSV files, validates and cleans data, stores records in SQLite, and generates business reports.

## Features

* Load multiple sales CSV files from a folder
* Validate required columns
* Clean invalid or incomplete records
* Detect invalid dates and numeric values
* Remove invalid quantities and prices
* Calculate revenue automatically
* Store cleaned data in SQLite
* Generate summary business reports
* Export CSV performance reports
* Export validation errors for review

## Technologies Used

* Python
* pandas
* SQLite
* pathlib

## Project Structure

```text
business-report-automation-pipeline/
│
├── data/
│   ├── input/
│   ├── output/
│   └── database/
│
├── src/
│   ├── main.py
│   ├── config.py
│   ├── file_loader.py
│   ├── cleaner.py
│   ├── database.py
│   └── report_generator.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## How It Works

### 1. Extract

The program reads every CSV file inside:

```text
data/input/
```

and combines them into a single DataFrame.

### 2. Transform

The data is cleaned and validated:

* Required columns are checked
* Invalid dates are removed
* Missing values are removed
* Negative quantities are removed
* Invalid prices are removed

A revenue column is created:

```text
revenue = quantity × unit_price
```

### 3. Load

The cleaned dataset is saved into an SQLite database:

```text
data/database/business_reports.db
```

Table:

```text
sales
```

### 4. Reporting

The program generates:

```text
summary_report.txt
product_performance.csv
store_performance.csv
category_performance.csv
validation_errors.csv
```

## Example Metrics

The pipeline calculates:

* Total Revenue
* Total Orders
* Average Order Value
* Best Product
* Best Store
* Best Category

## Example Output

```text
BUSINESS SALES REPORT
=====================

Total orders: 30
Invalid rows removed: 5

Total revenue: $12,345.00
Average order value: $411.50

Best product: Laptop - $4,250.00
Best store: North Branch - $3,780.00
Best category: Electronics - $7,950.00
```

## Running The Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python src/main.py
```

Generated reports will be available in:

```text
data/output/
```

## Future Improvements

* Duplicate order detection
* Payment method analysis
* Date range reporting
* Logging system
* PDF report generation
* Excel export
* Automated scheduling

## Author

Built as part of a Python portfolio focused on business automation, data processing, and freelance-ready projects.
