import pytest
import json
from unittest.mock import patch, MagicMock
from cpu_usage.streamer import KafkaStreamer
from cpu_usage.models import Metric

@patch("cpu_usage.streamer.Producer")
def test_kafka_streamer_send(mock_producer_class):
    """Test sending metrics to Kafka."""
    mock_producer = MagicMock()
    mock_producer_class.return_value = mock_producer
    
    config = {"bootstrap.servers": "localhost:9092"}
    topic = "test-topic"
    streamer = KafkaStreamer(config, topic)
    
    metric = Metric(
        hostname="test-host",
        ip_address="127.0.0.1",
        cpu_usage_percent=10.0,
        ram_usage_percent=20.0,
        timestamp="2026-02-16T12:00:00"
    )
    
    streamer.send(metric)
    
    mock_producer.produce.assert_called_once()
    args, kwargs = mock_producer.produce.call_args
    assert args[0] == topic
    assert json.loads(args[1]) == metric.model_dump()

@patch("cpu_usage.streamer.Producer")
def test_kafka_streamer_flush(mock_producer_class):
    """Test flushing the Kafka producer."""
    mock_producer = MagicMock()
    mock_producer_class.return_value = mock_producer
    
    streamer = KafkaStreamer({"bootstrap.servers": "localhost:9092"}, "topic")
    streamer.flush()
    
    mock_producer.flush.assert_called_once()
