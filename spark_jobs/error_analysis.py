from pyspark.sql import SparkSession
from pyspark.sql.functions import regexp_extract

spark = SparkSession.builder.appName("ErrorAnalysis").getOrCreate()  # type: ignore

logs = spark.read.text("data/access.log")

pattern = r'(\S+) - - \[(.*?)\] "(.*?) (.*?) HTTP.*" (\d+)'

parsed = logs.select(
    regexp_extract("value", pattern, 1).alias("ip"),
    regexp_extract("value", pattern, 2).alias("timestamp"),
    regexp_extract("value", pattern, 3).alias("method"),
    regexp_extract("value", pattern, 4).alias("url"),
    regexp_extract("value", pattern, 5).cast("integer").alias("status"),
)

# Error logs
errors = parsed.filter(parsed.status >= 400)

print("\nTotal Errors\n")

print(errors.count())

print("\nError Status Counts\n")

errors.groupBy("status").count().show()

spark.stop()
