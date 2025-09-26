from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("demo").getOrCreate()

data = [("Ali", 23), ("Sara", 29), ("Reza", 31)]
df = spark.createDataFrame(data, ["Name", "Age"])
df.show()
