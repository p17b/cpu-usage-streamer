import pytest
from unittest.mock import patch, MagicMock
from cpu_usage.collector import MetricCollector
from cpu_usage.models import Metric

@patch("cpu_usage.collector.psutil")
@patch("cpu_usage.collector.socket")
def test_collect_metrics(mock_socket, mock_psutil):
    """Test gathering CPU and RAM metrics."""
    # Setup mocks
    mock_psutil.cpu_percent.return_value = 25.5
    mock_psutil.virtual_memory.return_value.percent = 50.0
    mock_socket.gethostname.return_value = "test-host"
    mock_socket.gethostbyname.return_value = "127.0.0.1"
    
    collector = MetricCollector()
    metric = collector.collect()
    
    assert isinstance(metric, Metric)
    assert metric.hostname == "test-host"
    assert metric.ip_address == "127.0.0.1"
    assert metric.cpu_usage_percent == 25.5
    assert metric.ram_usage_percent == 50.0
    assert metric.timestamp is not None
