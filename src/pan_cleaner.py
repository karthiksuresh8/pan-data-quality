from pyspark.sql import SparkSession
from pyspark.sql.functions import trim, upper, col

def clean_pan_numbers(input_path, output_path):
    spark = SparkSession.builder.appName("PANValidation").getOrCreate()

    df = spark.read.csv(input_path, header=True)

    df_clean = (
        df.withColumn("pan_number", upper(trim(col("pan_number"))))
          .filter(col("pan_number").isNotNull())
          .dropDuplicates()
    )

    df_clean.write.mode("overwrite").parquet(output_path)

    return "Cleaning Completed"
