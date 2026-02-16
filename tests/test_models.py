import pytest
from pydantic import ValidationError
from cpu_usage.models import Metric
from datetime import datetime

def test_metric_model_valid():
    """Test valid metric data."""
    data = {
        "hostname": "test-host",
        "ip_address": "127.0.0.1",
        "cpu_usage_percent": 45.5,
        "ram_usage_percent": 60.2,
        "timestamp": datetime.now().isoformat()
    }
    metric = Metric(**data)
    assert metric.hostname == "test-host"
    assert metric.cpu_usage_percent == 45.5

def test_metric_model_invalid_types():
    """Test metric data with invalid types."""
    data = {
        "hostname": "test-host",
        "ip_address": "127.0.0.1",
        "cpu_usage_percent": "not-a-float",
        "ram_usage_percent": 60.2,
        "timestamp": datetime.now().isoformat()
    }
    with pytest.raises(ValidationError):
        Metric(**data)

def test_metric_model_missing_field():
    """Test metric data with missing required field."""
    data = {
        "hostname": "test-host",
        "ip_address": "127.0.0.1",
        "cpu_usage_percent": 45.5,
        # Missing ram_usage_percent
        "timestamp": datetime.now().isoformat()
    }
    with pytest.raises(ValidationError):
        Metric(**data)
