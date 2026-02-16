import json
import logging
from confluent_kafka import Producer
from cpu_usage.models import Metric

logger = logging.getLogger(__name__)

class KafkaStreamer:
    """
    Streamer responsible for sending metrics to a Kafka topic.
    """
    
    def __init__(self, config: dict, topic: str):
        """
        Initializes the Kafka producer.
        
        Args:
            config: Configuration dictionary for confluent_kafka.Producer.
            topic: The Kafka topic to send metrics to.
        """
        self.producer = Producer(config)
        self.topic = topic

    def _delivery_report(self, err, msg):
        """
        Callback for Kafka message delivery.
        
        Args:
            err: Error message (if any).
            msg: The delivered message.
        """
        if err is not None:
            logger.error(f"Message delivery failed: {err}")
        else:
            logger.debug(f"Message delivered to {msg.topic()} [{msg.partition()}]")

    def send(self, metric: Metric):
        """
        Serializes and sends a Metric object to Kafka.
        
        Args:
            metric: The Metric object to send.
        """
        try:
            message = metric.model_dump_json()
            self.producer.produce(
                self.topic, 
                message.encode('utf-8'), 
                callback=self._delivery_report
            )
            # Serve delivery reports (callbacks) from previous produce calls
            self.producer.poll(0)
        except Exception as e:
            logger.error(f"Failed to send metric to Kafka: {e}")

    def flush(self, timeout: float = 10.0):
        """
        Flushes any pending messages.
        
        Args:
            timeout: Maximum time to wait for flushing.
        """
        self.producer.flush(timeout)
