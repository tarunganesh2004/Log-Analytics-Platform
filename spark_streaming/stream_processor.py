from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("KafkaConsumer").getOrCreate()

df = (
    spark.readStream.format("kafka")
    .option("kafka.bootstrap.servers", "localhost:9092")
    .option("subscribe", "server_logs")
    .load()
)

query = df.selectExpr("CAST(value AS STRING)").writeStream.format("console").start()

query.awaitTermination()