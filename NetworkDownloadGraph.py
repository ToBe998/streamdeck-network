from plugins.dev_streamdeck_Network.GraphBase import GraphBase
from plugins.dev_streamdeck_Network.NetworkMonitor import get_network_monitor
from src.backend.DeckManagement.DeckController import DeckController
from src.backend.PageManagement.Page import Page
from src.backend.PluginManager.PluginBase import PluginBase

from PIL import Image


class NetworkDownloadGraph(GraphBase):
    CONTROLS_KEY_IMAGE = True
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.has_configuration = True
        self.network_monitor = get_network_monitor()
        # Initialize with zeros
        settings = self.get_settings()
        time_period = settings.get("time-period", 15)
        self.values = [0.0] * time_period

    def on_ready(self):
        # Initialize the graph display
        self.show_graph()

    def on_tick(self):
        self.network_monitor.update()
        download_rate = self.network_monitor.get_download_rate()
        # Convert to Mbps for the graph
        download_mbps = (download_rate * 8) / 1_000_000
        self.values.append(download_mbps)
        self.show_graph()
