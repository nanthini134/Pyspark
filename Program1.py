import findspark
findspark.init()

from pyspark.sql import SparkSession
from pyspark.sql.types import StringType

# Create Spark Session
spark = SparkSession.builder.appName("Non String Columns").getOrCreate()

# Sample data
data = [
    (1, "John", 34.5),
    (2, "Alice", 29.3),
    (3, "Bob", 41.0)
]

columns = ["ID", "Name", "Age"]

# Create DataFrame
df = spark.createDataFrame(data, columns)

# Find non-string columns
non_str_cols = [
    col for col in df.schema.fields
    if not isinstance(col.dataType, StringType)
]

# Print result
print(f"Number of non string columns: {len(non_str_cols)}")
