from pyspark.sql import SparkSession
from pyspark.sql import functions as f

spark = SparkSession \
    .builder \
    .appName("IntegerAverage") \
    .config("spark.log.level", "ERROR") \
    .getOrCreate()

# Create DataFrame representing the stream of input lines from connection to localhost:9999
input = spark \
    .readStream \
    .format("socket") \
    .option("host", "nc") \
    .option("port", 9999) \
    .load()

result =  input.select(f.avg(input.value))

query = result\
    .writeStream \
    .outputMode("complete") \
    .format("console") \
    .start()

query.awaitTermination()
