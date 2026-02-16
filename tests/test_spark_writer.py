import pytest
from unittest.mock import MagicMock, patch
from spark_reader.writer import write_parquet_stream

def test_write_parquet_stream():
    """Test that the Parquet write stream is correctly configured."""
    mock_df = MagicMock()
    
    mock_write_stream = MagicMock()
    mock_df.writeStream = mock_write_stream
    
    mock_format = MagicMock()
    mock_write_stream.format.return_value = mock_format
    
    mock_options = MagicMock()
    mock_format.options.return_value = mock_options
    
    mock_trigger = MagicMock()
    mock_options.trigger.return_value = mock_trigger
    
    mock_start = MagicMock()
    mock_trigger.start.return_value = mock_start
    
    output_path = "./data/metrics_warehouse/"
    checkpoint_path = "./data/checkpoints/"
    
    query = write_parquet_stream(mock_df, output_path, checkpoint_path)
    
    mock_write_stream.format.assert_called_with("parquet")
    mock_format.options.assert_called()
    mock_options.trigger.assert_called()
    mock_trigger.start.assert_called_with(output_path)
    assert query == mock_start
