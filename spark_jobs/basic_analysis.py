from pyspark.sql import SparkSession


spark=SparkSession.builder.appName("BasicLogAnalysis").getOrCreate() # pyright: ignore[reportAttributeAccessIssue]

logs=spark.read.text("data/access.log")

print("\nShowing Raw Logs\n")

logs.show(10, truncate=False)

print("\nTotal Logs\n")

print(logs.count())

spark.stop()