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
        self.has_configuration = True
        self.network_monitor = get_network_monitor()
    
    def on_ready(self):
        self.update()
        
    def on_tick(self):
        self.network_monitor.update()
        self.update()

    def get_config_rows(self) -> list:
        self.show_arrow_switch = Adw.SwitchRow(
            title="Show Arrow",
            subtitle="Display download arrow (↓) before rate"
        )
        
        self.label_position_row = Adw.ComboRow(
            title="Label Position",
            subtitle="Where to display the text"
        )
        
        # Add position options
        positions = Gtk.StringList()
        positions.append("Top")
        positions.append("Center")
        positions.append("Bottom")
        self.label_position_row.set_model(positions)
        
        # Load settings
        settings = self.get_settings()
        self.show_arrow_switch.set_active(settings.get("show_arrow", True))
        position = settings.get("label_position", "center")
        position_index = {"top": 0, "center": 1, "bottom": 2}.get(position, 1)
        self.label_position_row.set_selected(position_index)
        
        # Connect signals
        self.show_arrow_switch.connect("notify::active", self.on_setting_changed)
        self.label_position_row.connect("notify::selected", self.on_setting_changed)
        
        return [self.show_arrow_switch, self.label_position_row]
    
    def on_setting_changed(self, *args):
        settings = self.get_settings()
        settings["show_arrow"] = self.show_arrow_switch.get_active()
        position_index = self.label_position_row.get_selected()
        settings["label_position"] = ["top", "center", "bottom"][position_index]
        self.set_settings(settings)
        self.update()

    def update(self):
        settings = self.get_settings()
        show_arrow = settings.get("show_arrow", True)
        label_position = settings.get("label_position", "center")
        
        download_rate = self.network_monitor.get_download_rate()
        value, unit = self.network_monitor.format_rate_parts(download_rate)
        
        arrow = "↓ " if show_arrow else ""
        
        # Set main label based on position
        if label_position == "top":
            self.set_top_label(text=f"{arrow}{value}", font_size=18)
            self.set_bottom_label(text=unit, font_size=12, color=[200, 200, 200])
            self.set_center_label(text="")
        elif label_position == "bottom":
            self.set_bottom_label(text=f"{arrow}{value}", font_size=18)
            self.set_top_label(text=unit, font_size=12, color=[200, 200, 200])
            self.set_center_label(text="")
        else:  # center
            self.set_top_label(text=f"{arrow}{value}", font_size=20)
            self.set_bottom_label(text=unit, font_size=12, color=[180, 180, 180])
            self.set_center_label(text="")
