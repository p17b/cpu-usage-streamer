from pyspark.sql.types import StructType, StructField, StringType, DoubleType

"""
Spark schema definition for resource metrics.
This schema matches the Pydantic Metric model defined in src/cpu_usage/models.py.
"""

METRIC_SCHEMA = StructType([
    StructField("hostname", StringType(), False),
    StructField("ip_address", StringType(), False),
    StructField("cpu_usage_percent", DoubleType(), False),
    StructField("ram_usage_percent", DoubleType(), False),
    StructField("timestamp", StringType(), False)
])
