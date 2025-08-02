# spark_etl.py
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year, month

spark = SparkSession.builder.appName("RetailETL").getOrCreate()

# Read raw CSV from local or S3
df = spark.read.csv("s3://retail-raw-data/sales_data.csv", header=True, inferSchema=True)

# Data transformation
df_clean = df.dropna(subset=["order_id", "amount"])     .withColumn("amount", col("amount").cast("double"))     .filter(col("amount") > 0)     .withColumn("year", year(col("date")))     .withColumn("month", month(col("date")))

# Write to S3 in parquet format
df_clean.write.mode("overwrite").parquet("s3://retail-processed-data/sales/")
spark.stop()
