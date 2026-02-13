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


class NetworkConnectionStatus(ActionBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.has_configuration = False
        self.network_monitor = get_network_monitor()
    
    def on_ready(self):
        self.update()
        
    def on_tick(self):
        self.update()

    def update(self):
        is_connected = self.network_monitor.is_connected()
        
        if is_connected:
            self.set_center_label(text="Connected", font_size=16)
            # Set background to green to indicate connection
            self.set_background_color([0, 255, 0, 100])
        else:
            self.set_center_label(text="Disconnected", font_size=14)
            # Set background to red to indicate no connection
            self.set_background_color([255, 0, 0, 100])
