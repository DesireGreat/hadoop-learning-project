# hadoop-learning-project
Hands-on Big Data project using Hadoop HDFS and Apache Spark (PySpark) for distributed data storage, Word Count, and sales data analysis.
# Hadoop & Apache Spark – Big Data Practical

A hands-on Big Data project demonstrating distributed data storage using **Hadoop HDFS** and data processing using **Apache Spark (PySpark)**.

This project includes an HDFS setup, a Word Count application, and a sales data analysis application using Spark DataFrames.

## Project Overview

The project demonstrates how data can be stored in HDFS and processed using Apache Spark.

### Implemented Applications

**1. Word Count using PySpark**
- Reads a text file directly from HDFS.
- Splits text into individual words.
- Counts the frequency of each word.
- Saves the processed output back to HDFS.

**2. Sales Data Analysis using PySpark**
- Reads a CSV sales dataset from HDFS.
- Creates a Spark DataFrame with an inferred schema.
- Calculates revenue using price × quantity.
- Calculates total revenue.
- Analyzes revenue by product, city, and category.
- Calculates the total quantity sold for each product.

## Technologies Used

| Technology | Purpose |
|---|---|
| Apache Hadoop 3.5.0 | Distributed storage framework |
| HDFS | Distributed file storage |
| Apache Spark 4.2.0 | Data processing |
| PySpark | Python API for Apache Spark |
| Python | Application development |
| Java 21 | Runtime environment |
| Ubuntu 24.04 on WSL2 | Linux development environment |
| Visual Studio Code | Code editor |

## Project Structure

```text
Hadoop-Spark-Practical/
│
├── data/
│   └── sales.csv
│
├── input/
│   └── sample.txt
│
├── programs/
│   ├── word_count.py
│   └── sales_analysis.py
│
├── assgnment/
│
├── req.txt
├── .gitignore
└── README.md
```

*Note: Hadoop and Spark installation directories, downloaded archives, and local HDFS storage are excluded from version control.*

## HDFS Workflow

1. Start the Hadoop HDFS services.
2. Create the required directories in HDFS.
3. Upload the input datasets into HDFS.
4. Read the datasets using Spark.
5. Perform data processing and analysis.
6. Save the processed results back to HDFS.

### HDFS Input Locations

```text
/input/sample.txt
/input/sales/sales.csv
```

### HDFS Output Locations

```text
/output/wordcount
/output/wordcount_clean
```

## Sales Analysis Results

The sales application processes 20 sample sales orders.

| Analysis | Result |
|---|---:|
| Total Revenue | ₹534,000 |
| Highest Revenue Product | Laptop |
| Laptop Revenue | ₹325,000 |
| Highest Revenue City | Ranchi |
| Ranchi Revenue | ₹257,000 |
| Highest Quantity Sold | Mouse (10 units) |
| Electronics Revenue | ₹459,000 |
| Furniture Revenue | ₹75,000 |

## Setup and Execution

### Prerequisites

- Java 21
- Apache Hadoop
- Apache Spark
- Python
- Ubuntu / WSL2 (used in this implementation)

Configure the Java, Hadoop, and Spark environment variables before execution.

### Start HDFS

```bash
sudo service ssh start
start-dfs.sh
```

Verify the Hadoop processes:

```bash
jps
```

### Run Word Count

```bash
spark-submit programs/word_count.py
```

### Run Sales Analysis

```bash
spark-submit programs/sales_analysis.py
```

### View HDFS Files

```bash
hdfs dfs -ls /
```

View the sales dataset:

```bash
hdfs dfs -cat /input/sales/sales.csv
```

View the Word Count output:

```bash
hdfs dfs -cat /output/wordcount_clean/part-00000
```

## Learning Outcomes

Through this project, I gained practical experience with:

- Configuring a local Hadoop environment.
- Understanding HDFS architecture and file operations.
- Uploading and retrieving files from HDFS.
- Working with Apache Spark and PySpark.
- Understanding RDD transformations and actions.
- Creating and manipulating Spark DataFrames.
- Performing grouping, aggregation, and sorting operations.
- Processing data stored in HDFS using Spark.

## Project Scope

This is an educational, single-node implementation developed using WSL2 and Ubuntu. HDFS uses a replication factor of 1 in this environment.

The project demonstrates fundamental concepts of distributed storage and data processing on a local system.

## Author

**Akanksha Narayan**

B.Tech – Computer Science and Engineering

GitHub: [@DesireGreat](https://github.com/DesireGreat)

---

*Developed as a hands-on learning project for Big Data technologies.*
