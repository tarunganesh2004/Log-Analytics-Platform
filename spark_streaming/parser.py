from pyspark.sql.functions import split, col


def parse_logs(df):

    logs = df.selectExpr("CAST(value AS STRING)")

    split_col = split(col("value"), "\\|")

    parsed = logs.select(
        split_col.getItem(0).alias("ip"),
        split_col.getItem(1).alias("timestamp"),
        split_col.getItem(2).alias("method"),
        split_col.getItem(3).alias("url"),
        split_col.getItem(4).cast("int").alias("status"),
    )

    return parsed