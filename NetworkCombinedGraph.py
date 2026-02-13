from plugins.dev_streamdeck_Network.NetworkMonitor import get_network_monitor
from src.backend.PluginManager.ActionBase import ActionBase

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


class NetworkCombinedGraph(ActionBase):
    CONTROLS_KEY_IMAGE = True
    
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
        # Create custom color rows
        self.upload_color_row = self.create_color_row("Upload Color:")
        self.download_color_row = self.create_color_row("Download Color:")
        self.upload_fill_color_row = self.create_color_row("Upload Fill Color:")
        self.download_fill_color_row = self.create_color_row("Download Fill Color:")
        
        # Line width
        self.line_width_row = Adw.SpinRow.new_with_range(1, 30, 1)
        self.line_width_row.set_title("Line Width:")

        # Time period
        self.time_period_row = Adw.SpinRow.new_with_range(1, 60, 1)
        self.time_period_row.set_title("Time Period (s):")

        # Dynamic scaling
        self.dynamic_scaling_row = Adw.SwitchRow(title="Dynamic Y-axis Scaling:")
        self.toggle_dynamic_scaling_on_press_row = Adw.SwitchRow(title="Toggle Dynamic Y-axis Scaling on Press:")
        
        # Max rate options
        self.max_upload_row = Adw.SpinRow.new_with_range(0, 10000, 1)
        self.max_upload_row.set_title("Max Upload Rate (Mbps):")
        self.max_upload_row.set_subtitle("Maximum Y-axis value for upload (0 = auto)")
        
        self.max_download_row = Adw.SpinRow.new_with_range(0, 10000, 1)
        self.max_download_row.set_title("Max Download Rate (Mbps):")
        self.max_download_row.set_subtitle("Maximum Y-axis value for download (0 = auto)")
        
        # Load settings
        settings = self.get_settings()
        upload_color = settings.get("upload-color", [100, 200, 255, 255])
        download_color = settings.get("download-color", [100, 255, 100, 255])
        upload_fill = settings.get("upload-fill-color", [100, 200, 255, 100])
        download_fill = settings.get("download-fill-color", [100, 255, 100, 100])
        
        self.upload_color_row.color_button.set_rgba(self.prepare_color(upload_color))
        self.download_color_row.color_button.set_rgba(self.prepare_color(download_color))
        self.upload_fill_color_row.color_button.set_rgba(self.prepare_color(upload_fill))
        self.download_fill_color_row.color_button.set_rgba(self.prepare_color(download_fill))
        
        self.line_width_row.set_value(settings.get("line-width", 3))
        self.time_period_row.set_value(settings.get("time-period", 15))
        self.dynamic_scaling_row.set_active(settings.get("dynamic-scaling", False))
        self.toggle_dynamic_scaling_on_press_row.set_active(settings.get("toggle-dynamic-scaling-on-press", False))
        
        self.max_upload_row.set_value(settings.get("max-upload", 100))
        self.max_download_row.set_value(settings.get("max-download", 100))
        
        # Connect signals
        self.upload_color_row.color_button.connect("color-set", self.on_upload_color_change)
        self.download_color_row.color_button.connect("color-set", self.on_download_color_change)
        self.upload_fill_color_row.color_button.connect("color-set", self.on_upload_fill_color_change)
        self.download_fill_color_row.color_button.connect("color-set", self.on_download_fill_color_change)
        
        self.line_width_row.connect("changed", self.on_line_width_change)
        self.time_period_row.connect("changed", self.on_time_period_change)
        self.dynamic_scaling_row.connect("notify::active", self.on_dynamic_scaling_change)
        self.toggle_dynamic_scaling_on_press_row.connect("notify::active", self.on_dynamic_scaling_toggle_on_press_change)
        
        self.max_upload_row.connect("changed", self.on_max_rate_change)
        self.max_download_row.connect("changed", self.on_max_rate_change)
        
        # Return all rows
        return [
            self.upload_color_row, 
            self.upload_fill_color_row,
            self.download_color_row,
            self.download_fill_color_row,
            self.line_width_row, 
            self.time_period_row, 
            self.dynamic_scaling_row, 
            self.toggle_dynamic_scaling_on_press_row,
            self.max_upload_row,
            self.max_download_row
        ]
    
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
    
    def on_upload_fill_color_change(self, button):
        color = self.upload_fill_color_row.color_button.get_rgba()
        settings = self.get_settings()
        settings["upload-fill-color"] = [
            round(color.red * 255),
            round(color.green * 255),
            round(color.blue * 255),
            round(color.alpha * 255)
        ]
        self.set_settings(settings)
        self.show_combined_graph()
    
    def on_download_fill_color_change(self, button):
        color = self.download_fill_color_row.color_button.get_rgba()
        settings = self.get_settings()
        settings["download-fill-color"] = [
            round(color.red * 255),
            round(color.green * 255),
            round(color.blue * 255),
            round(color.alpha * 255)
        ]
        self.set_settings(settings)
        self.show_combined_graph()
    
    def on_line_width_change(self, spin):
        settings = self.get_settings()
        settings["line-width"] = spin.get_value()
        self.set_settings(settings)
        self.show_combined_graph()

    def on_time_period_change(self, spin):
        settings = self.get_settings()
        settings["time-period"] = int(spin.get_value())
        self.set_settings(settings)
        self.set_values_length(int(spin.get_value()))
        self.show_combined_graph()

    def on_dynamic_scaling_change(self, switch, *args):
        settings = self.get_settings()
        settings["dynamic-scaling"] = switch.get_active()
        self.set_settings(settings)
        self.show_combined_graph()

    def on_dynamic_scaling_toggle_on_press_change(self, switch, *args):
        settings = self.get_settings()
        settings["toggle-dynamic-scaling-on-press"] = switch.get_active()
        self.set_settings(settings)
    
    def on_max_rate_change(self, spin):
        settings = self.get_settings()
        settings["max-upload"] = self.max_upload_row.get_value()
        settings["max-download"] = self.max_download_row.get_value()
        self.set_settings(settings)
        self.show_combined_graph()
    
    def on_key_down(self):
        settings = self.get_settings()
        if not settings.get("toggle-dynamic-scaling-on-press", False):
            return
        settings["dynamic-scaling"] = not settings.get("dynamic-scaling", False)
        self.set_settings(settings)

        if hasattr(self, "dynamic_scaling_row"):
            self.dynamic_scaling_row.set_active(settings["dynamic-scaling"])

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
        if image is not None:
            self.set_media(image=image)

    def get_combined_graph(self) -> Image:
        """Generate combined upload/download graph."""
        try:
            settings = self.get_settings()
            time_period = settings.get("time-period", 15)
            self.set_values_length(time_period)
            
            upload_color = self.conv_color_to_plt(settings.get("upload-color", [100, 200, 255, 255]))
            download_color = self.conv_color_to_plt(settings.get("download-color", [100, 255, 100, 255]))
            upload_fill = self.conv_color_to_plt(settings.get("upload-fill-color", [100, 200, 255, 100]))
            download_fill = self.conv_color_to_plt(settings.get("download-fill-color", [100, 255, 100, 100]))
            line_width = settings.get("line-width", 3)
            dynamic_scaling = settings.get("dynamic-scaling", False)
            max_upload = settings.get("max-upload", 100)
            max_download = settings.get("max-download", 100)
            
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
            ax.plot(self.upload_values, color=upload_color, linewidth=line_width, alpha=0.9)
            ax.plot(self.download_values, color=download_color, linewidth=line_width, alpha=0.9)
            
            # Fill areas with transparency
            ax.fill_between(range(len(self.upload_values)), self.upload_values, 
                            color=upload_fill[:3], alpha=upload_fill[3])
            ax.fill_between(range(len(self.download_values)), self.download_values, 
                            color=download_fill[:3], alpha=download_fill[3])
            
            # Hide spines
            for spine in ax.spines.values():
                spine.set_visible(False)
            
            ax.margins(0)
            ax.axis('off')
            
            # Set Y-axis scaling
            if dynamic_scaling:
                max_val = max(
                    max(self.upload_values) if self.upload_values else 1, 
                    max(self.download_values) if self.download_values else 1
                )
                ax.set_ylim(0, max(max_val, 1))
            else:
                # Use configured max rates
                if max_upload > 0 and max_download > 0:
                    # Both are set - use the larger value to accommodate both graphs
                    y_max = max(max_upload, max_download)
                    ax.set_ylim(0, y_max)
                elif max_upload > 0:
                    # Only upload is set
                    ax.set_ylim(0, max_upload)
                elif max_download > 0:
                    # Only download is set
                    ax.set_ylim(0, max_download)
                else:
                    # Both are 0 - auto-detect from data
                    max_val = max(
                        max(self.upload_values) if self.upload_values else 1,
                        max(self.download_values) if self.download_values else 1
                    )
                    ax.set_ylim(0, max(max_val, 1))
            
            # Draw and convert to image
            canvas.draw()
            buf = io.BytesIO()
            canvas.print_png(buf)
            buf.seek(0)
            img = Image.open(buf)
            
            plt.close()
            
            return img
        
        except Exception as e:
            print(f"Error generating combined graph: {e}")
            # Return None on error
            return None
    
    def conv_color_to_plt(self, color: list[int]) -> list[float]:
        return [c / 255 for c in color]
