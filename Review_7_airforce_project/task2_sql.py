from pyspark.sql import SparkSession
from pyspark.sql.functions import avg

# Start Spark
spark = SparkSession.builder \
    .appName("Task2") \
    .getOrCreate()

# Load missions.csv
missions_df = spark.read.csv(
    "hdfs:///airforce/raw/missions.csv",
    header=True,
    inferSchema=True
)

# Load targets.csv
targets_df = spark.read.csv(
    "hdfs:///airforce/raw/targets.csv",
    header=True,
    inferSchema=True
)

# Show Data
print("MISSIONS")
missions_df.show()

print("TARGETS")
targets_df.show()

# Join DataFrames
joined_df = missions_df.join(
    targets_df,
    on="target_id",
    how="inner"
)

print("JOINED DATA")
joined_df.show()

# Average bombs by country
avg_bombs = missions_df.groupBy(
    "country"
).agg(
    avg("bombs_dropped").alias("avg_bombs")
)

print("AVERAGE BOMBS")
avg_bombs.show()

# Top targets
top_targets = targets_df.orderBy(
    targets_df.destruction_score.desc()
)

print("TOP TARGETS")
top_targets.show()

# Save Outputs
avg_bombs.write.mode("overwrite") \
    .parquet(
    "/airforce/output/bombing_trends.parquet"
)

top_targets.write.mode("overwrite") \
    .parquet(
    "/airforce/output/top_targets.parquet"
)

print("TASK 2 COMPLETED")

spark.stop()