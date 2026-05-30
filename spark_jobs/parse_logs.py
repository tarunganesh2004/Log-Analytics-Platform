from pyspark.sql import SparkSession
from pyspark.sql.functions import regexp_extract

spark = SparkSession.builder.appName("ParseLogs").getOrCreate()

logs = spark.read.text("data/access.log")

pattern = r'(\S+) - - \[(.*?)\] "(.*?) (.*?) HTTP.*" (\d+)'

parsed_logs = logs.select(
    regexp_extract("value", pattern, 1).alias("ip"),
    regexp_extract("value", pattern, 2).alias("timestamp"),
    regexp_extract("value", pattern, 3).alias("method"),
    regexp_extract("value", pattern, 4).alias("url"),
    regexp_extract("value", pattern, 5).alias("status"),
)

parsed_logs.show(10, truncate=False)

parsed_logs.printSchema()

spark.stop()