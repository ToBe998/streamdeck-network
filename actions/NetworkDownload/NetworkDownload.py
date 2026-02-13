from src.backend.PluginManager.ActionBase import ActionBase
from src.backend.DeckManagement.DeckController import DeckController
from src.backend.PageManagement.Page import Page
from src.backend.PluginManager.PluginBase import PluginBase

import os
from plugins.dev_streamdeck_Network.NetworkMonitor import get_network_monitor

# Import gtk modules
import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw


class NetworkDownload(ActionBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.has_configuration = False
        self.network_monitor = get_network_monitor()
    
    def on_ready(self):
        self.update()
        
    def on_tick(self):
        self.network_monitor.update()
        self.update()

    def update(self):
        download_rate = self.network_monitor.get_download_rate()
        formatted_rate = self.network_monitor.format_rate(download_rate)
        self.set_center_label(text=f"↓ {formatted_rate}", font_size=16)
