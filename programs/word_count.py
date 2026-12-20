import re
from pyspark.sql import SparkSession


# ---------------------------------------------------------
# 1. Create a SparkSession
# ---------------------------------------------------------
spark = SparkSession.builder \
    .appName("HDFS Word Count") \
    .getOrCreate()


# ---------------------------------------------------------
# 2. Read the text file from HDFS
# ---------------------------------------------------------
df = spark.read.text(
    "hdfs://localhost:9000/input/sample.txt"
)


# ---------------------------------------------------------
# 3. Convert DataFrame to RDD
# ---------------------------------------------------------
rdd = df.rdd


# ---------------------------------------------------------
# 4. Extract the actual text from each Row
# ---------------------------------------------------------
lines = rdd.map(lambda row: row.value)


# ---------------------------------------------------------
# 5. Clean and split each line into words
# ---------------------------------------------------------
def clean_text(line):
    line = line.lower()
    line = re.sub(r'[^a-z\s]', '', line)
    return line.split()


clean_words = lines.flatMap(clean_text)


# ---------------------------------------------------------
# 6. Convert every word into (word, 1)
# ---------------------------------------------------------
clean_pairs = clean_words.map(
    lambda word: (word, 1)
)


# ---------------------------------------------------------
# 7. Add counts for identical words
# ---------------------------------------------------------
clean_counts = clean_pairs.reduceByKey(
    lambda a, b: a + b
)


# ---------------------------------------------------------
# 8. Sort words by frequency
# ---------------------------------------------------------
sorted_by_frequency = clean_counts.sortBy(
    lambda x: x[1],
    ascending=False
)


# ---------------------------------------------------------
# 9. Display the result
# ---------------------------------------------------------
print("\n===== WORD COUNT RESULT =====")

for word, count in sorted_by_frequency.collect():
    print(f"{word}: {count}")


# ---------------------------------------------------------
# 10. Convert result into strings
# ---------------------------------------------------------
#formatted_counts = clean_counts.map(
 #   lambda x: f"{x[0]}: {x[1]}"
#)
formatted_counts = sorted_by_frequency.map(
    lambda x: f"{x[0]}: {x[1]}"
)


# ---------------------------------------------------------
# 11. Save the result back to HDFS
# ---------------------------------------------------------
formatted_counts.saveAsTextFile(
    "hdfs://localhost:9000/output/wordcount_clean"
)


# ---------------------------------------------------------
# 12. Stop Spark
# ---------------------------------------------------------
spark.stop()
