from plugins.dev_streamdeck_Network.GraphBase import GraphBase
from plugins.dev_streamdeck_Network.NetworkMonitor import get_network_monitor
from src.backend.DeckManagement.DeckController import DeckController
from src.backend.PageManagement.Page import Page
from src.backend.PluginManager.PluginBase import PluginBase

from PIL import Image
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('agg')
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
import io

# Import gtk
import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, Gdk


class NetworkCombinedGraph(GraphBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.has_configuration = True
        self.network_monitor = get_network_monitor()
        # Initialize with zeros
        settings = self.get_settings()
        time_period = settings.get("time-period", 15)
        self.upload_values = [0.0] * time_period
        self.download_values = [0.0] * time_period

    def on_ready(self):
        # Initialize the graph display
        self.show_combined_graph()

    def on_tick(self):
        self.network_monitor.update()
        upload_rate = self.network_monitor.get_upload_rate()
        download_rate = self.network_monitor.get_download_rate()
        
        # Convert to Mbps for the graph
        upload_mbps = (upload_rate * 8) / 1_000_000
        download_mbps = (download_rate * 8) / 1_000_000
        
        self.upload_values.append(upload_mbps)
        self.download_values.append(download_mbps)
        
        self.show_combined_graph()

    def get_config_rows(self) -> list:
        # Use parent config for basic settings
        parent_rows = super().get_config_rows()
        
        # Add upload color row
        self.upload_color_row = self.create_color_row("Upload Color:")
        self.download_color_row = self.create_color_row("Download Color:")
        
        # Load settings
        settings = self.get_settings()
        upload_color = settings.get("upload-color", [100, 200, 255, 255])
        download_color = settings.get("download-color", [100, 255, 100, 255])
        
        self.upload_color_row.color_button.set_rgba(self.prepare_color(upload_color))
        self.download_color_row.color_button.set_rgba(self.prepare_color(download_color))
        
        # Connect signals
        self.upload_color_row.color_button.connect("color-set", self.on_upload_color_change)
        self.download_color_row.color_button.connect("color-set", self.on_download_color_change)
        
        # Return combined rows
        return [self.upload_color_row, self.download_color_row] + parent_rows[:4] + parent_rows[5:]
    
    def create_color_row(self, label_text):
        row = Adw.PreferencesRow()
        main_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, hexpand=True,
                          margin_top=10, margin_bottom=10, margin_start=15, margin_end=15)
        row.set_child(main_box)
        
        color_label = Gtk.Label(label=label_text, hexpand=True, xalign=0)
        main_box.append(color_label)
        
        color_button = Gtk.ColorButton(use_alpha=True)
        main_box.append(color_button)
        
        row.color_button = color_button
        row.color_label = color_label
        return row
    
    def on_upload_color_change(self, button):
        color = self.upload_color_row.color_button.get_rgba()
        settings = self.get_settings()
        settings["upload-color"] = [
            round(color.red * 255),
            round(color.green * 255),
            round(color.blue * 255),
            round(color.alpha * 255)
        ]
        self.set_settings(settings)
        self.show_combined_graph()
    
    def on_download_color_change(self, button):
        color = self.download_color_row.color_button.get_rgba()
        settings = self.get_settings()
        settings["download-color"] = [
            round(color.red * 255),
            round(color.green * 255),
            round(color.blue * 255),
            round(color.alpha * 255)
        ]
        self.set_settings(settings)
        self.show_combined_graph()

    def set_values_length(self, length: int):
        if len(self.upload_values) > length:
            self.upload_values = self.upload_values[-length:]
            self.download_values = self.download_values[-length:]
        elif len(self.upload_values) < length:
            for _ in range(length - len(self.upload_values)):
                self.upload_values.insert(0, 0)
                self.download_values.insert(0, 0)

    def show_combined_graph(self):
        image = self.get_combined_graph()
        if image is None:
            return
        self.set_media(image=image)

    def get_combined_graph(self) -> Image:
        settings = self.get_settings()
        time_period = settings.get("time-period", 15)
        self.set_values_length(time_period)
        
        upload_color = self.conv_color_to_plt(settings.get("upload-color", [100, 200, 255, 255]))
        download_color = self.conv_color_to_plt(settings.get("download-color", [100, 255, 100, 255]))
        line_width = settings.get("line-width", 3)
        dynamic_scaling = settings.get("dynamic-scaling", False)
        
        # Create a new figure with a transparent background
        fig = plt.figure(figsize=(6, 6))
        fig.patch.set_alpha(0)
        fig.patch.set_facecolor('none')
        
        canvas = FigureCanvas(fig)
        
        # Plot the data
        ax = plt.Axes(fig, [0., 0., 1., 1.])
        ax.set_axis_off()
        fig.add_axes(ax)
        
        # Plot both lines
        ax.plot(self.upload_values, color=upload_color, linewidth=line_width, label='Upload', alpha=0.9)
        ax.plot(self.download_values, color=download_color, linewidth=line_width, label='Download', alpha=0.9)
        
        # Fill areas with transparency
        ax.fill_between(range(len(self.upload_values)), self.upload_values, 
                        color=upload_color[:3], alpha=upload_color[3] * 0.3)
        ax.fill_between(range(len(self.download_values)), self.download_values, 
                        color=download_color[:3], alpha=download_color[3] * 0.3)
        
        # Hide spines
        for spine in ax.spines.values():
            spine.set_visible(False)
        
        ax.margins(0)
        ax.axis('off')
        
        # Set Y-axis scaling
        if not dynamic_scaling:
            max_val = max(max(self.upload_values) if self.upload_values else 1, 
                         max(self.download_values) if self.download_values else 1)
            ax.set_ylim(0, max(max_val, 1))
        
        # Draw and convert to image
        canvas.draw()
        buf = io.BytesIO()
        canvas.print_png(buf)
        buf.seek(0)
        img = Image.open(buf)
        
        plt.close()
        
        return img
    
    def conv_color_to_plt(self, color: list[int]) -> list[float]:
        return [c / 255 for c in color]
