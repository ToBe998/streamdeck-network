# Network Plugin for StreamController

A comprehensive StreamController plugin for monitoring network metrics in real-time on your Stream Deck.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

This plugin provides multiple configurable actions for displaying network metrics as text or real-time graphs:

### Text-Based Actions

- **Upload Rate**: Display current upload speed with automatic unit formatting (b/s, Kb/s, Mb/s, Gb/s)
- **Download Rate**: Display current download speed with automatic unit formatting
- **Combined Rate**: Show both upload and download rates on a single button
- **Connection Status**: Visual indicator showing network connectivity status (green = connected, red = disconnected)

### Graph-Based Actions

- **Upload Graph**: Real-time visualization of upload speeds
- **Download Graph**: Real-time visualization of download speeds  
- **Combined Graph**: Dual-line graph showing both upload and download speeds simultaneously

All rates are averaged over a 5-second window for smooth, stable readings.

## Installation

### From StreamController Plugin Store (Recommended)

1. Open StreamController
2. Navigate to the Plugin Store
3. Search for "Network"
4. Click Install

### Manual Installation

1. Download or clone this repository
2. Copy the plugin folder to your StreamController plugins directory:
   - **Flatpak**: `~/.var/app/com.core447.StreamController/data/plugins/`
   - **System**: `~/.streamcontroller/plugins/`
3. Restart StreamController
4. The Network actions will appear in your action list

## Requirements

- Python 3.x
- psutil >= 5.9.0
- matplotlib >= 3.5.0
- Pillow >= 9.0.0
- StreamController >= 1.0.0-alpha

Dependencies are automatically installed when the plugin is loaded.

## Actions Reference

### Network Upload

Displays the current upload rate as text.

**Configuration Options:**
- Show Arrow: Toggle upload arrow (↑) prefix
- Font Size: Adjust text size (8-48)

### Network Download

Displays the current download rate as text.

**Configuration Options:**
- Show Arrow: Toggle download arrow (↓) prefix
- Font Size: Adjust text size (8-48)

### Network Combined

Shows both upload and download rates on one button (two lines).

**Configuration Options:**
- Show Arrows: Toggle direction arrows (↑/↓)
- Font Size: Adjust text size (8-48)

### Connection Status

Visual indicator of network connectivity.

**Behavior:**
- Green background: Network connected
- Red background: Network disconnected
- No configuration needed

### Network Upload Graph

Real-time graph visualization of upload speeds in Mbps.

**Configuration Options:**
- Line Color: Customize graph line color and transparency
- Fill Color: Customize area fill color and transparency
- Line Width: Adjust thickness (1-30)
- Time Period: History window (1-60 seconds)
- Dynamic Y-axis Scaling: Auto-scale to current max value
- Toggle Scaling on Press: Change scaling mode by pressing button
- Max Rate: Set fixed Y-axis maximum in Mbps (0 = auto)

### Network Download Graph

Real-time graph visualization of download speeds in Mbps.

**Configuration Options:**
Same as Upload Graph

### Network Combined Graph

Displays both upload and download as separate lines on one graph.

**Configuration Options:**
- Upload Color / Download Color: Separate line colors
- Upload Fill / Download Fill: Separate fill colors
- Line Width: Thickness for both lines (1-30)
- Time Period: History window (1-60 seconds)
- Dynamic Y-axis Scaling: Auto-scale to current max value
- Toggle Scaling on Press: Change scaling mode by pressing button
- Max Upload / Download Rate: Set individual Y-axis maximums (0 = auto)

## Usage Tips

### Labels

Text actions provide content for all three label positions (Top, Center, Bottom). To control which labels are displayed:

1. Add the action to a button
2. Click the three-dot menu (⋮) next to the action in sidebar
3. Click the "Aa" icon
4. Enable/disable desired label positions

### Graph Display

For graph actions to work properly:

1. Add the action to a button
2. Click the three-dot menu (⋮)
3. Click the image icon to allow the action to control the button background

### Performance

- All actions share a single network monitor instance for efficiency
- Graphs use multiprocessing to prevent UI blocking
- Measurements are averaged over 5 seconds to reduce noise

## Troubleshooting

### Graphs not displaying

- Ensure you've enabled image control in the action menu (⋮ → image icon)
- Check logs for matplotlib errors: `~/.var/app/com.core447.StreamController/data/logs/logs.log`

### Inaccurate readings

- Network statistics are system-wide and include all network activity
- Initial readings may fluctuate until the 5-second average window fills
- Very brief network spikes might be smoothed out by averaging

### Plugin not loading

- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check StreamController version compatibility
- Review logs for import errors

## Development

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for development setup and guidelines.

### Project Structure

```
streamdeck-network/
├── main.py                      # Plugin registration
├── plugin.json                  # Metadata configuration
├── NetworkMonitor.py            # Network monitoring singleton
├── GraphBase.py                 # Base class for graph actions
├── NetworkUploadGraph.py        # Upload graph action
├── NetworkDownloadGraph.py      # Download graph action
├── NetworkCombinedGraph.py      # Combined graph action
└── actions/                     # Text-based actions
    ├── NetworkUpload/
    ├── NetworkDownload/
    ├── NetworkCombined/
    └── NetworkConnectionStatus/
```

## Credits

- Based on the [StreamController PluginTemplate](https://github.com/StreamController/PluginTemplate)
- Inspired by the [OSPlugin](https://github.com/StreamController/OSPlugin)
- Built for [StreamController](https://github.com/StreamController/StreamController) by Core447

## License

MIT License - see [LICENSE](LICENSE) file for details.

Copyright (c) 2026 StreamDeck Network Plugin Contributors

## Support

- **Issues**: [GitHub Issues](https://github.com/StreamController/NetworkPlugin/issues)
- **Discussions**: [GitHub Discussions](https://github.com/StreamController/NetworkPlugin/discussions)
- **StreamController**: [Main Repository](https://github.com/StreamController/StreamController)

---

Made with ❤️ for the StreamController community
