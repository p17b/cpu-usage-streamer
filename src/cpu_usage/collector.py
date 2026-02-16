import psutil
import socket
from datetime import datetime
from cpu_usage.models import Metric

class MetricCollector:
    """
    Collector responsible for gathering system CPU and RAM metrics.
    """
    
    def __init__(self):
        """Initializes the collector."""
        self.hostname = socket.gethostname()
        try:
            self.ip_address = socket.gethostbyname(self.hostname)
        except socket.gaierror:
            self.ip_address = "127.0.0.1"

    def collect(self) -> Metric:
        """
        Gathers current CPU and RAM usage and returns a Metric object.
        
        Returns:
            Metric: A Pydantic model containing the gathered metrics.
        """
        cpu_usage = psutil.cpu_percent(interval=None)
        ram_usage = psutil.virtual_memory().percent
        timestamp = datetime.now().isoformat()
        
        return Metric(
            hostname=self.hostname,
            ip_address=self.ip_address,
            cpu_usage_percent=cpu_usage,
            ram_usage_percent=ram_usage,
            timestamp=timestamp
        )
