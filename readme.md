# Real-Time Log Analytics Platform

A Big Data project that processes and analyzes server logs in real time using Apache Kafka, Apache Spark Structured Streaming, and Flask.

The system simulates live web server traffic, streams logs through Kafka, processes them using Spark Structured Streaming, performs real-time analytics, and displays results on a dashboard.

---

## Project Architecture

```text
                    +----------------+
                    | Log Generator  |
                    +----------------+
                             |
                             v
                    +----------------+
                    | Apache Kafka   |
                    |  server_logs   |
                    +----------------+
                             |
                             v
              +-------------------------------+
              | Spark Structured Streaming    |
              +-------------------------------+
                             |
            +----------------+----------------+
            |                |                |
            v                v                v
      Status Counts      Top URLs        Top IPs
            |                |                |
            +----------------+----------------+
                             |
                             v
                    +----------------+
                    | Flask Dashboard|
                    +----------------+
```

---

## Features

### Real-Time Log Streaming
- Generates continuous web server logs
- Publishes logs to Kafka topic

### Streaming Analytics
- Reads logs from Kafka
- Parses log entries
- Processes logs using Spark Structured Streaming

### Analytics Performed
- Status Code Distribution
- Most Visited URLs
- Most Active IP Addresses

### Dashboard
- Displays analytics results
- Updates automatically as new logs arrive

---

## Technologies Used

| Technology | Purpose |
|------------|----------|
| Apache Kafka | Event Streaming |
| Apache Spark | Stream Processing |
| PySpark | Python API for Spark |
| Flask | Dashboard |
| Pandas | Data Handling |
| Python | Application Development |

---

## Project Structure

```text
log-analytics-platform/

├── producer/
│   └── log_producer.py
│
├── spark_streaming/
│   ├── analytics.py
│   ├── parser.py
│   └── stream_processor.py
│
├── dashboard/
│   ├── app.py
│   └── templates/
│       └── index.html
│
├── output/
│   ├── status_counts/
│   ├── top_urls/
│   └── top_ips/
│
├── checkpoints/
│   ├── status_counts/
│   ├── top_urls/
│   └── top_ips/
│
├── config/
│   └── settings.py
│
├── requirements.txt
│
└── README.md
```

---

## Log Format

Generated logs follow the format:

```text
IP|Timestamp|Method|URL|StatusCode
```

Example:

```text
192.168.1.1|2026-05-30 10:15:23|GET|/login|404
```

---

## Analytics Generated

### Status Code Analytics

Example:

| Status | Count |
|----------|-------|
| 200 | 125 |
| 404 | 18 |
| 500 | 7 |

---

### Top URLs

Example:

| URL | Count |
|------|--------|
| /home | 95 |
| /login | 74 |
| /products | 50 |

---

### Top IP Addresses

Example:

| IP Address | Count |
|------------|--------|
| 192.168.1.1 | 85 |
| 10.0.0.1 | 62 |

---

## Prerequisites

### Java

Verify installation:

```bash
java -version
```

Recommended:
- Java 11
- Java 17

---

### Apache Kafka

Verify:

```bash
kafka-topics.sh --version
```

---

### Apache Spark

Verify:

```bash
spark-submit --version
```

Recommended:
- Spark 3.5+

---

### Python

Verify:

```bash
python --version
```

Recommended:
- Python 3.10+

---

## Installation

Clone the repository:

```bash
git clone <https://github.com/tarunganesh2004/Log-Analytics-Platform.git>
cd Log-Analytics-Platform
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Kafka Setup

### Start Zookeeper

```bash
zookeeper-server-start.sh config/zookeeper.properties
```

---

### Start Kafka Broker

```bash
kafka-server-start.sh config/server.properties
```

---

### Create Kafka Topic

```bash
kafka-topics.sh \
--create \
--topic server_logs \
--bootstrap-server localhost:9092
```

Verify topic:

```bash
kafka-topics.sh \
--list \
--bootstrap-server localhost:9092
```

Expected:

```text
server_logs
```

---

## Running the Project

### Step 1: Start Log Producer

```bash
python producer/log_producer.py
```

Expected output:

```text
192.168.1.1|2026-05-30 11:15:23|GET|/home|200
```

---

### Step 2: Start Spark Analytics

```bash
spark-submit spark_streaming/analytics.py
```

Spark will:
- Consume logs from Kafka
- Parse records
- Generate analytics
- Save results to output folders

---

### Step 3: Start Dashboard

```bash
python dashboard/app.py
```

Open browser:

```text
http://localhost:5000
```

---

## Spark Streaming Workflow

```text
Kafka Topic
      |
      v
Spark Reads Stream
      |
      v
Parse Log Records
      |
      v
Generate Analytics
      |
      v
Write Results
      |
      v
Dashboard Visualization
```

---

## Big Data Concepts Demonstrated

### Apache Kafka
- Producers
- Topics
- Partitions
- Message Streaming

### Apache Spark
- Structured Streaming
- DataFrames
- Aggregations
- Distributed Processing

### Data Engineering
- Real-Time Data Pipelines
- Stream Processing
- ETL Workflow
- Checkpointing

### Fault Tolerance
- Kafka Persistence
- Spark Checkpoints
- Stream Recovery

---

## Future Enhancements

### Level 5

#### Window Analytics

Requests per minute:

```text
Last 1 Minute:
Requests = 120
```

---

#### Error Rate Monitoring

Track:

```text
404 Rate
500 Rate
401 Rate
```

---

#### Suspicious IP Detection

Identify:

- Brute Force Attempts
- Excessive Requests
- Potential DDoS Sources

---

### Level 6

#### Hadoop HDFS Integration

Store logs in:

```text
HDFS
```

instead of local storage.

---

#### Docker Deployment

Containerize:

- Kafka
- Spark
- Dashboard

---

### Level 7

#### Cloud Deployment

Deploy using:

- Apache Spark Cluster
- Hadoop Cluster
- Cloud Storage

---

## Learning Outcomes

After completing this project, you will understand:

- Apache Kafka Architecture
- Spark Structured Streaming
- Real-Time Data Pipelines
- Stream Processing
- Data Engineering Fundamentals
- Distributed Systems Concepts
- Analytics Dashboard Development

---

## Author

Naga Sai Tarun Ganesh Emadabathuni

Big Data | Data Engineering | Apache Spark | Apache Kafka | Real-Time Analytics
