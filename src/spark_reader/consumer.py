from pyspark.sql import SparkSession, DataFrame

def get_kafka_stream(spark: SparkSession, bootstrap_servers: str, topic: str) -> DataFrame:
    """
    Configures and returns a Spark Structured Streaming DataFrame from Kafka.
    
    Args:
        spark: The active SparkSession.
        bootstrap_servers: Comma-separated list of Kafka brokers.
        topic: The Kafka topic to subscribe to.
        
    Returns:
        DataFrame: A streaming DataFrame representing the Kafka messages.
    """
    return (
        spark.readStream
        .format("kafka")
        .options(**{
            "kafka.bootstrap.servers": bootstrap_servers,
            "subscribe": topic,
            "startingOffsets": "latest",
            "failOnDataLoss": "false"
        })
        .load()
    )
