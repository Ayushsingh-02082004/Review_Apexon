from pyspark.sql import SparkSession
from pyspark.sql.functions import avg

# Start Spark
spark = SparkSession.builder \
    .appName("Mission Planning Optimization") \
    .getOrCreate()

# Load WWII Data
wwii_df = spark.read.csv(
    "hdfs:///airforce/raw/wwii_missions.csv",
    header=True,
    inferSchema=True
)

# Load Korean War Data
korean_df = spark.read.csv(
    "hdfs:///airforce/raw/korean_war.csv",
    header=True,
    inferSchema=True
)

# Load Vietnam War Data
vietnam_df = spark.read.csv(
    "hdfs:///airforce/raw/vietnam_war.csv",
    header=True,
    inferSchema=True
)

print("WWII DATA")
wwii_df.show()

print("KOREAN WAR DATA")
korean_df.show()

print("VIETNAM WAR DATA")
vietnam_df.show()

# Create Temp Views
wwii_df.createOrReplaceTempView("wwii_missions")

korean_df.createOrReplaceTempView("korean_war")

vietnam_df.createOrReplaceTempView("vietnam_war")

# Combine All Wars
combined_df = wwii_df.union(korean_df) \
                     .union(vietnam_df)

print("COMBINED DATA")
combined_df.show()

# Average Success Rate by Aircraft
mission_efficiency = combined_df.groupBy(
    "aircraft_type"
).agg(
    avg("success_rate").alias("avg_success_rate")
)

print("MISSION EFFICIENCY")
mission_efficiency.show()

# Simple Route Optimization
routes = [
    ("Guam", "IwoJima", "Tokyo", 1247),
    ("London", "Berlin", "Dresden", 980),
    ("Osan", "Seoul", "Pyongyang", 650)
]

route_df = spark.createDataFrame(
    routes,
    ["source", "refuel_base", "target", "distance_km"]
)

print("ROUTE OPTIMIZATION")
route_df.show()

# Save Outputs
mission_efficiency.write.mode("overwrite") \
    .parquet(
    "/airforce/output/mission_efficiency.parquet"
)

route_df.write.mode("overwrite") \
    .json(
    "/airforce/output/route_optimizations.json"
)

print("TASK 4 COMPLETED")

spark.stop()
