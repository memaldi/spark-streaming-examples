from pyspark.sql import SparkSession

spark = SparkSession \
    .builder \
    .appName("IntegerMultiplication") \
    .config("spark.log.level", "ERROR") \
    .getOrCreate()

# Create DataFrame representing the stream of input lines from connection to localhost:9999
input = spark \
    .readStream \
    .format("socket") \
    .option("host", "nc") \
    .option("port", 9999) \
    .load()

result =  input.withColumn("multiplication", input.value * 2)

query = result\
    .writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

query.awaitTermination()
