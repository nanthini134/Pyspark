import findspark
findspark.init()

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, count

spark = SparkSession.builder.appName("VowelCheck").getOrCreate()

data = [
    ("apple",),
    ("banana",),
    ("grape",),
    ("orange",),
    ("kiwi",),
    ("umbrella",)
]

columns = ["Word"]

df = spark.createDataFrame(data, columns)

vowel_cond = col("Word").substr(1, 1).isin(["a", "e", "i", "o", "u"])

df = df.withColumn(
    "StartsWithVowel",
    when(vowel_cond, 1).otherwise(0)
)

result = (
    df.groupBy("StartsWithVowel")
     .agg(count("*").alias("Count"))
     .withColumn(
         "Category",
         when(col("StartsWithVowel") == 1, "Vowel").otherwise("Consonant")
     )
)

result.show()
