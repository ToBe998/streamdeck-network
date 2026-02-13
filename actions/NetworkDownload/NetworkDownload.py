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
        
        self.font_size_row = Adw.SpinRow.new_with_range(8, 48, 1)
        self.font_size_row.set_title("Font Size")
        self.font_size_row.set_subtitle("Size of the text displayed")
        
        self.label_position_model = Gtk.StringList()
        self.label_position_model.append("Top")
        self.label_position_model.append("Center")
        self.label_position_model.append("Bottom")
        
        self.label_position_row = Adw.ComboRow(
            model=self.label_position_model,
            title="Label Position",
            subtitle="Where to display the text"
        )
        
        # Load settings
        settings = self.get_settings()
        self.show_arrow_switch.set_active(settings.get("show_arrow", True))
        self.font_size_row.set_value(settings.get("font_size", 16))
        
        position = settings.get("label_position", "bottom")
        position_index = {"top": 0, "center": 1, "bottom": 2}.get(position, 2)
        self.label_position_row.set_selected(position_index)
        
        # Connect signals
        self.show_arrow_switch.connect("notify::active", self.on_setting_changed)
        self.font_size_row.connect("changed", self.on_setting_changed)
        self.label_position_row.connect("notify::selected", self.on_setting_changed)
        
        return [self.show_arrow_switch, self.font_size_row, self.label_position_row]
    
    def on_setting_changed(self, *args):
        settings = self.get_settings()
        settings["show_arrow"] = self.show_arrow_switch.get_active()
        settings["font_size"] = int(self.font_size_row.get_value())
        
        position_index = self.label_position_row.get_selected()
        position_map = ["top", "center", "bottom"]
        settings["label_position"] = position_map[position_index]
        
        self.set_settings(settings)
        self.update()

    def update(self):
        settings = self.get_settings()
        show_arrow = settings.get("show_arrow", True)
        font_size = settings.get("font_size", 16)
        position = settings.get("label_position", "bottom")
        
        download_rate = self.network_monitor.get_download_rate()
        formatted_rate = self.network_monitor.format_rate(download_rate)
        
        arrow = "↓ " if show_arrow else ""
        text = f"{arrow}{formatted_rate}"
        
        # Display rate at configured position
        if position == "top":
            self.set_top_label(text=text, font_size=font_size)
        elif position == "center":
            self.set_center_label(text=text, font_size=font_size)
        else:  # bottom
            self.set_bottom_label(text=text, font_size=font_size)
