from pydantic import BaseModel, Field
from datetime import datetime

class Metric(BaseModel):
    """
    Pydantic model representing CPU and RAM usage metrics.
    
    Attributes:
        hostname: The name of the host system.
        ip_address: The IP address of the host system.
        cpu_usage_percent: The CPU usage percentage.
        ram_usage_percent: The RAM usage percentage.
        timestamp: The ISO 8601 timestamp of when the metrics were captured.
    """
    hostname: str = Field(..., description="The name of the host system")
    ip_address: str = Field(..., description="The IP address of the host system")
    cpu_usage_percent: float = Field(..., description="The CPU usage percentage", ge=0, le=100)
    ram_usage_percent: float = Field(..., description="The RAM usage percentage", ge=0, le=100)
    timestamp: str = Field(..., description="The ISO 8601 timestamp of when the metrics were captured")
