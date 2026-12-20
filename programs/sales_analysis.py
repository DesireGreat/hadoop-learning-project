from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, desc


# --------------------------------------------------
# STEP 1: Create Spark Session
# --------------------------------------------------

spark = SparkSession.builder \
    .appName("Sales Analysis") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# --------------------------------------------------
# STEP 2: Read CSV file from HDFS
# --------------------------------------------------

df = spark.read \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .csv("hdfs://localhost:9000/input/sales/sales.csv")


# --------------------------------------------------
# STEP 3: Display the original data
# --------------------------------------------------

print("\n===== SALES DATA =====")

df.show()


# --------------------------------------------------
# STEP 4: Display the structure of the data
# --------------------------------------------------

print("\n===== DATA SCHEMA =====")

df.printSchema()


# --------------------------------------------------
# STEP 5: Calculate revenue for every order
#
# Revenue = Price × Quantity
# --------------------------------------------------

sales_df = df.withColumn(
    "revenue",
    col("price") * col("quantity")
)


# --------------------------------------------------
# STEP 6: Display sales with calculated revenue
# --------------------------------------------------

print("\n===== SALES WITH REVENUE =====")

sales_df.show()


# --------------------------------------------------
# STEP 7: Calculate total revenue
# --------------------------------------------------

total_revenue = sales_df.select(
    sum("revenue").alias("total_revenue")
).collect()[0]["total_revenue"]


print("\n===== TOTAL REVENUE =====")
print(f"₹{total_revenue}")


# --------------------------------------------------
# STEP 8: Revenue by product
# --------------------------------------------------

product_revenue = sales_df.groupBy(
    "product"
).agg(
    sum("revenue").alias("total_revenue")
).orderBy(
    desc("total_revenue")
)


print("\n===== REVENUE BY PRODUCT =====")

product_revenue.show()

    
# --------------------------------------------------
# STEP 9: Revenue by city
# --------------------------------------------------

city_revenue = sales_df.groupBy(
    "city"
).agg(
    sum("revenue").alias("total_revenue")
).orderBy(
    desc("total_revenue")
)


print("\n===== REVENUE BY CITY =====")

city_revenue.show()


# --------------------------------------------------
# STEP 10: Quantity sold by product
# --------------------------------------------------

product_quantity = sales_df.groupBy(
    "product"
).agg(
    sum("quantity").alias("total_quantity")
).orderBy(
    desc("total_quantity")
)


print("\n===== QUANTITY SOLD BY PRODUCT =====")

product_quantity.show()


# --------------------------------------------------
# STEP 11: Revenue by category
# --------------------------------------------------

category_revenue = sales_df.groupBy(
    "category"
).agg(
    sum("revenue").alias("total_revenue")
).orderBy(
    desc("total_revenue")
)


print("\n===== REVENUE BY CATEGORY =====")

category_revenue.show()


# --------------------------------------------------
# STEP 12: Stop Spark
# --------------------------------------------------

spark.stop()
