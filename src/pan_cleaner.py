from pyspark.sql import SparkSession
from pyspark.sql.functions import trim, upper, col

spark = SparkSession.builder.appName("PANValidation").getOrCreate()

df = spark.read.csv("dbfs:/FileStore/pan_numbers.csv", header=True)

df_clean = df.withColumn("pan_number", upper(trim(col("pan_number")))) \
             .filter(col("pan_number").isNotNull()) \
             .dropDuplicates()

df_clean.write.mode("overwrite").parquet("dbfs:/FileStore/pan_cleaned")
