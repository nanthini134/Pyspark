import findspark
findspark.init()

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, substring, count

spark = SparkSession.builder.appName("FirstLetterCount").getOrCreate()

data = [
    ("Alice",), ("Bob",), ("Charlie",), ("David",),
    ("Eve",), ("Amy",), ("Aaron",), ("Brian",)
]

columns = ["Name"]

df = spark.createDataFrame(data, columns)

result = (
    df.withColumn("First Letter", substring(col("Name"), 1, 1))
     .groupBy("First Letter")
     .agg(count("*").alias("count"))
     .orderBy(col("count").desc())
     .limit(5)
)

print(result.collect())
