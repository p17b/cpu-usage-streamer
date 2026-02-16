import os
import time
import logging
import signal
import sys
from typing import Dict, Any
from cpu_usage.collector import MetricCollector
from cpu_usage.streamer import KafkaStreamer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def run_agent(kafka_config: Dict[str, Any], topic: str, interval: float):
    """
    Runs the main agent loop: collects metrics and streams them to Kafka.
    
    Args:
        kafka_config: Kafka producer configuration.
        topic: Target Kafka topic.
        interval: Polling interval in seconds.
    """
    logger.info(f"Starting Resource Metric Streamer agent (interval: {interval}s)")
    
    collector = MetricCollector()
    streamer = KafkaStreamer(kafka_config, topic)
    
    try:
        while True:
            metric = collector.collect()
            logger.info(f"Captured metrics: CPU={metric.cpu_usage_percent}% RAM={metric.ram_usage_percent}%")
            
            streamer.send(metric)
            
            time.sleep(interval)
    except (KeyboardInterrupt, InterruptedError):
        logger.info("Agent stopping...")
    finally:
        streamer.flush()
        logger.info("Agent stopped.")

def main():
    """Main entry point for the application."""
    # Get configuration from environment variables
    bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    topic = os.getenv("KAFKA_TOPIC", "resource_metrics")
    interval = float(os.getenv("METRIC_POLLING_INTERVAL", "5.0"))
    
    kafka_config = {
        'bootstrap.servers': bootstrap_servers,
        'client.id': socket.gethostname() if 'socket' in sys.modules else 'cpu-usage-agent'
    }
    
    # Handle the fact that socket might not be imported yet if called directly
    import socket
    kafka_config['client.id'] = socket.gethostname()

    run_agent(kafka_config, topic, interval)

if __name__ == "__main__":
    main()
