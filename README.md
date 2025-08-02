# Retail Sales Data Pipeline

This project demonstrates a basic ETL pipeline using PySpark and AWS services. It simulates retail sales data ingestion, cleaning, transformation, and analysis using:

- AWS S3 for storage
- PySpark for processing
- Manual data quality checks (similar to Deequ)
- Athena for SQL-based querying

## Structure

- **scripts/spark_etl.py** – PySpark job to clean and transform raw CSVs.
- **scripts/dq_checks.py** – Validates key data quality rules.
- **aws/** – Contains Glue job config and Athena queries.
- **data/** – Placeholder for raw and processed data.

## Skills Highlighted

- PySpark ETL
- Data Quality Validation
- AWS S3, Glue, Athena
- Scalable pipeline development

## To Do

- Upload raw CSV to `s3://retail-raw-data/`
- Run `spark_etl.py` via Spark cluster or AWS Glue
- Validate output with `dq_checks.py`
- Query processed data using Athena
