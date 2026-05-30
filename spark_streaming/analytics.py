from pyspark.sql import SparkSession
from parser import parse_logs

spark = SparkSession.builder.appName("RealtimeAnalytics").getOrCreate()

df = (
    spark.readStream.format("kafka")
    .option("kafka.bootstrap.servers", "localhost:9092")
    .option("subscribe", "server_logs")
    .load()
)

parsed = parse_logs(df)

# ----------------------------------
# STATUS COUNTS
# ----------------------------------

status_counts = parsed.groupBy("status").count()

status_query = (
    status_counts.writeStream.outputMode("complete")
    .format("csv")
    .option("path", "output/status_counts")
    .option("checkpointLocation", "checkpoints/status_counts")
    .start()
)

# ----------------------------------
# TOP URLS
# ----------------------------------

top_urls = parsed.groupBy("url").count()

url_query = (
    top_urls.writeStream.outputMode("complete")
    .format("csv")
    .option("path", "output/top_urls")
    .option("checkpointLocation", "checkpoints/top_urls")
    .start()
)

# ----------------------------------
# TOP IPS
# ----------------------------------

top_ips = parsed.groupBy("ip").count()

ip_query = (
    top_ips.writeStream.outputMode("complete")
    .format("csv")
    .option("path", "output/top_ips")
    .option("checkpointLocation", "checkpoints/top_ips")
    .start()
)

spark.streams.awaitAnyTermination()