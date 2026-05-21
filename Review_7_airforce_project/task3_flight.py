from pyspark.sql import SparkSession
from pyspark.sql.functions import avg
from pyspark.sql.window import Window
from pyspark.sql.functions import count

# Start Spark
spark = SparkSession.builder \
    .appName("Flight Safety Analytics") \
    .getOrCreate()

# Load flight header data
flight_df = spark.read.csv(
    "hdfs:///airforce/raw/flight_header.csv",
    header=True,
    inferSchema=True
)

# Load flight sensor data
sensor_df = spark.read.csv(
    "hdfs:///airforce/raw/all_flights.csv",
    header=True,
    inferSchema=True
)

print("FLIGHT HEADER DATA")
flight_df.show()

print("SENSOR DATA")
sensor_df.show()

# Join both DataFrames
joined_df = flight_df.join(
    sensor_df,
    on="flight_id",
    how="inner"
)

print("JOINED DATA")
joined_df.show()

# Average Flight Duration
avg_duration = flight_df.select(
    avg("duration_hours")
)

print("AVERAGE FLIGHT DURATION")
avg_duration.show()

# Flights per tail_number using Window Function
window_spec = Window.partitionBy("tail_number")

flight_stats = joined_df.withColumn(
    "flight_count",
    count("flight_id").over(window_spec)
)

print("FLIGHT STATS")
flight_stats.show()

# RPM Anomaly Detection
anomaly_df = joined_df.filter(
    joined_df.max_rpm > 5000
)

print("RPM ANOMALIES")
anomaly_df.show()

# Save Outputs
anomaly_df.write.mode("overwrite") \
    .parquet(
    "/airforce/output/maintenance_alerts.parquet"
)

flight_stats.write.mode("overwrite") \
    .parquet(
    "/airforce/output/flight_stats.parquet"
)

print("TASK 3 COMPLETED")

spark.stop()
