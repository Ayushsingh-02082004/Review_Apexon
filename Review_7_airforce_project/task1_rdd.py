from pyspark.sql import SparkSession
from pyspark.sql import Row

# Create Spark Session
spark = SparkSession.builder \
    .appName("Aircraft Detection Analytics") \
    .getOrCreate()

# Spark Context
sc = spark.sparkContext

# Load CSV from HDFS
rdd = sc.textFile(
    "hdfs:///airforce/raw/aircraft_annotations.csv"
)

# Remove Header
header = rdd.first()

data_rdd = rdd.filter(
    lambda row: row != header
)

# Split CSV Columns         
split_rdd = data_rdd.map(
    lambda x: x.split(",")
)

# Show Sample Records
print("Sample Records:")
print(split_rdd.take(5))

# Aircraft Type Frequency
aircraft_counts = split_rdd.map(
    lambda x: (x[1], 1)
).reduceByKey(
    lambda a, b: a + b
)

print("Aircraft Counts:")
print(aircraft_counts.collect())

# Filter F16 Variants
f16_rdd = split_rdd.filter(
    lambda x: "F-16" in x[1]
)

print("F16 Records:")
print(f16_rdd.collect())

# Bounding Box Calculation
bbox_rdd = split_rdd.map(
    lambda x: (
        x[0],
        int(x[4]) - int(x[2]),
        int(x[5]) - int(x[3])
    )
)

print("Bounding Box Sizes:")
print(bbox_rdd.collect())

# Average Bounding Box Size
bbox_sizes = bbox_rdd.map(
    lambda x: (x[1], x[2])
)

total = bbox_sizes.reduce(
    lambda a, b: (
        a[0] + b[0],
        a[1] + b[1]
    )
)

count = bbox_sizes.count()

avg_width = total[0] / count
avg_height = total[1] / count

print("Average Width:", avg_width)
print("Average Height:", avg_height)

# Convert Aircraft Counts to DataFrame
df_counts = aircraft_counts.map(
    lambda x: Row(
        aircraft_type=x[0],
        total=x[1]
    )
).toDF()

print("Aircraft Count DataFrame:")
df_counts.show()

# Save as Parquet
df_counts.write.mode("overwrite") \
    .parquet(
    "/airforce/output/aircraft_type_counts.parquet"
)

# Convert F16 Records to DataFrame
f16_df = f16_rdd.map(
    lambda x: Row(
        image_id=x[0],
        aircraft_type=x[1],
        xmin=x[2],
        ymin=x[3],
        xmax=x[4],
        ymax=x[5]
    )
).toDF()

# Save JSON
f16_df.write.mode("overwrite") \
    .json(
    "/airforce/output/f16_locations.json"
)

print("TASK 1 COMPLETED SUCCESSFULLY")

spark.stop()