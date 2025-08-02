-- Sample Athena Queries
CREATE EXTERNAL TABLE IF NOT EXISTS sales_data (
  order_id STRING,
  date STRING,
  customer_id STRING,
  amount DOUBLE,
  region STRING,
  year INT,
  month INT
)
STORED AS PARQUET
LOCATION 's3://retail-processed-data/sales/';

SELECT region, SUM(amount) AS total_sales FROM sales_data GROUP BY region;
