import pytest
from unittest.mock import MagicMock, patch
from spark_reader.consumer import get_kafka_stream

@patch("spark_reader.consumer.SparkSession")
def test_get_kafka_stream(mock_spark_session):
    """Test that the Kafka stream is correctly configured."""
    mock_spark = MagicMock()
    mock_spark_session.builder.getOrCreate.return_value = mock_spark
    
    mock_read_stream = MagicMock()
    mock_spark.readStream = mock_read_stream
    
    mock_format = MagicMock()
    mock_read_stream.format.return_value = mock_format
    
    mock_options = MagicMock()
    mock_format.options.return_value = mock_options
    
    # Mocking the load() call
    mock_load = MagicMock()
    mock_options.load.return_value = mock_load
    
    bootstrap_servers = "localhost:9092"
    topic = "resource_metrics"
    
    stream_df = get_kafka_stream(mock_spark, bootstrap_servers, topic)
    
    mock_read_stream.format.assert_called_with("kafka")
    mock_format.options.assert_called()
    mock_options.load.assert_called()
    assert stream_df == mock_load
