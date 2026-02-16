from pyspark.sql.types import StructType, StructField, StringType, DoubleType
from spark_reader.schema import METRIC_SCHEMA

def test_metric_schema():
    """Test that the Spark schema correctly matches the Metric model."""
    assert isinstance(METRIC_SCHEMA, StructType)
    
    expected_fields = {
        "hostname": StringType(),
        "ip_address": StringType(),
        "cpu_usage_percent": DoubleType(),
        "ram_usage_percent": DoubleType(),
        "timestamp": StringType()
    }
    
    actual_fields = {f.name: f.dataType for f in METRIC_SCHEMA.fields}
    
    assert len(actual_fields) == len(expected_fields)
    for field_name, expected_type in expected_fields.items():
        assert actual_fields[field_name] == expected_type
