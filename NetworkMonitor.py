import psutil
import time
from collections import deque
from threading import Lock


class NetworkMonitor:
    """Monitors network statistics and calculates upload/download rates."""
    
    def __init__(self, averaging_window: int = 5):
        """
        Initialize the network monitor.
        
        Args:
            averaging_window: Number of seconds to average rates over
        """
        self.averaging_window = averaging_window
        self.measurements = deque(maxlen=averaging_window + 1)
        self.lock = Lock()
        self._last_stats = None
        self._last_time = None
        
    def update(self):
        """Update network statistics."""
        try:
            with self.lock:
                current_stats = psutil.net_io_counters()
                current_time = time.time()
                
                if self._last_stats is not None and self._last_time is not None:
                    time_delta = current_time - self._last_time
                    
                    if time_delta > 0:
                        bytes_sent_delta = current_stats.bytes_sent - self._last_stats.bytes_sent
                        bytes_recv_delta = current_stats.bytes_recv - self._last_stats.bytes_recv
                        
                        upload_rate = bytes_sent_delta / time_delta
                        download_rate = bytes_recv_delta / time_delta
                        
                        self.measurements.append({
                            'time': current_time,
                            'upload_rate': upload_rate,
                            'download_rate': download_rate
                        })
                
                self._last_stats = current_stats
                self._last_time = current_time
        except Exception as e:
            # Log error but don't crash - return to allow graceful degradation
            print(f"NetworkMonitor update error: {e}")
            pass
    
    def get_upload_rate(self) -> float:
        """Get average upload rate in bytes per second."""
        with self.lock:
            if not self.measurements:
                return 0.0
            
            rates = [m['upload_rate'] for m in self.measurements]
            return sum(rates) / len(rates)
    
    def get_download_rate(self) -> float:
        """Get average download rate in bytes per second."""
        with self.lock:
            if not self.measurements:
                return 0.0
            
            rates = [m['download_rate'] for m in self.measurements]
            return sum(rates) / len(rates)
    
    def is_connected(self) -> bool:
        """Check if there's an active network connection."""
        try:
            # Check if any network interface is up
            addrs = psutil.net_if_addrs()
            stats = psutil.net_if_stats()
            
            for interface, stat_list in stats.items():
                if interface != 'lo' and stat_list.isup:
                    # Interface is up, check if it has an IP address
                    if interface in addrs:
                        for addr in addrs[interface]:
                            # Check for IPv4 or IPv6 address
                            if addr.family in (2, 10):  # AF_INET or AF_INET6
                                return True
            return False
        except Exception:
            return False
    
    @staticmethod
    def format_rate(rate_bytes_per_sec: float) -> str:
        """Format rate in human-readable format."""
        # Convert to bits per second
        rate_bits = rate_bytes_per_sec * 8
        
        if rate_bits < 1000:
            return f"{rate_bits:.0f} b/s"
        elif rate_bits < 1_000_000:
            return f"{rate_bits / 1000:.1f} Kb/s"
        elif rate_bits < 1_000_000_000:
            return f"{rate_bits / 1_000_000:.1f} Mb/s"
        else:
            return f"{rate_bits / 1_000_000_000:.1f} Gb/s"
    
    @staticmethod
    def format_rate_parts(rate_bytes_per_sec: float) -> tuple[str, str]:
        """Format rate as separate value and unit parts."""
        # Convert to bits per second
        rate_bits = rate_bytes_per_sec * 8
        
        if rate_bits < 1000:
            return f"{rate_bits:.0f}", "b/s"
        elif rate_bits < 1_000_000:
            return f"{rate_bits / 1000:.1f}", "Kb/s"
        elif rate_bits < 1_000_000_000:
            return f"{rate_bits / 1_000_000:.1f}", "Mb/s"
        else:
            return f"{rate_bits / 1_000_000_000:.1f}", "Gb/s"


# Global network monitor instance shared across actions
_network_monitor = None


def get_network_monitor() -> NetworkMonitor:
    """Get the global network monitor instance."""
    global _network_monitor
    if _network_monitor is None:
        _network_monitor = NetworkMonitor(averaging_window=5)
    return _network_monitor
