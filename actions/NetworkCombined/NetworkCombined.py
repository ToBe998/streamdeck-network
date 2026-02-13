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


class NetworkCombined(ActionBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.has_configuration = True
        self.network_monitor = get_network_monitor()
    
    def on_ready(self):
        self.update()
        
    def on_tick(self):
        self.network_monitor.update()
        self.update()

    def get_config_rows(self) -> list:
        self.show_arrow_switch = Adw.SwitchRow(
            title="Show Arrows",
            subtitle="Display arrows (↑/↓) before rates"
        )
        
        self.font_size_row = Adw.SpinRow.new_with_range(8, 48, 1)
        self.font_size_row.set_title("Font Size")
        self.font_size_row.set_subtitle("Size of the text displayed")
        
        # Load settings
        settings = self.get_settings()
        self.show_arrow_switch.set_active(settings.get("show_arrow", True))
        self.font_size_row.set_value(settings.get("font_size", 16))
        
        # Connect signals
        self.show_arrow_switch.connect("notify::active", self.on_setting_changed)
        self.font_size_row.connect("changed", self.on_setting_changed)
        
        return [self.show_arrow_switch, self.font_size_row]
    
    def on_setting_changed(self, *args):
        settings = self.get_settings()
        settings["show_arrow"] = self.show_arrow_switch.get_active()
        settings["font_size"] = int(self.font_size_row.get_value())
        self.set_settings(settings)
        self.update()

    def update(self):
        settings = self.get_settings()
        show_arrow = settings.get("show_arrow", True)
        font_size = settings.get("font_size", 16)
        
        upload_rate = self.network_monitor.get_upload_rate()
        download_rate = self.network_monitor.get_download_rate()
        
        upload_formatted = self.network_monitor.format_rate(upload_rate)
        download_formatted = self.network_monitor.format_rate(download_rate)
        
        upload_arrow = "↑ " if show_arrow else ""
        download_arrow = "↓ " if show_arrow else ""
        
        # Combine both rates with newline
        text = f"{upload_arrow}{upload_formatted}\n{download_arrow}{download_formatted}"
        
        # Set all label positions - user controls which ones to display via StreamController UI
        self.set_top_label(text=text, font_size=font_size)
        self.set_center_label(text=text, font_size=font_size)
        self.set_bottom_label(text=text, font_size=font_size)
