import pytest
import time
from unittest.mock import patch, MagicMock
from cpu_usage.main import run_agent

@patch("cpu_usage.main.MetricCollector")
@patch("cpu_usage.main.KafkaStreamer")
@patch("cpu_usage.main.time.sleep", side_effect=InterruptedError)
def test_run_agent_loop(mock_sleep, mock_streamer_class, mock_collector_class):
    """Test the main agent loop (at least one iteration)."""
    mock_collector = MagicMock()
    mock_collector_class.return_value = mock_collector
    mock_streamer = MagicMock()
    mock_streamer_class.return_value = mock_streamer
    
    mock_metric = MagicMock()
    mock_collector.collect.return_value = mock_metric
    
    # We don't use pytest.raises here because run_agent catches InterruptedError
    run_agent(
        kafka_config={"bootstrap.servers": "localhost:9092"},
        topic="test-topic",
        interval=1.0
    )
    
    mock_collector.collect.assert_called_once()
    mock_streamer.send.assert_called_once_with(mock_metric)
    mock_sleep.assert_called_once_with(1.0)
    mock_streamer.flush.assert_called_once()
