# dq_checks.py
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("DQChecks").getOrCreate()
df = spark.read.parquet("s3://retail-processed-data/sales/")

# Check 1: Null values
null_check = df.filter("order_id IS NULL OR amount IS NULL").count()

# Check 2: Negative or zero amounts
neg_check = df.filter("amount <= 0").count()

# Check 3: Distinct order count
distinct_orders = df.select("order_id").distinct().count()

print(f"Null Check Failures: {null_check}")
print(f"Invalid Amount Entries: {neg_check}")
print(f"Distinct Order IDs: {distinct_orders}")

spark.stop()
