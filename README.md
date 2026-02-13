# Network Plugin for StreamController

A StreamController plugin for monitoring network metrics.

## Features

This plugin provides configurable network metrics that can be displayed as text or graphs:

- **Upload Rate**: Current upload rate averaged over 5 seconds
- **Download Rate**: Current download rate averaged over 5 seconds  
- **Connection Status**: Visual indicator of network connectivity
- **Upload Graph**: Real-time graph of upload speeds
- **Download Graph**: Real-time graph of download speeds

## Installation

1. Clone or download this repository to your StreamController plugins directory
2. Restart StreamController
3. The Network actions will be available in the action list

## Actions

### Network Upload
Displays the current upload rate as text with automatic unit formatting (b/s, Kb/s, Mb/s, Gb/s).

### Network Download
Displays the current download rate as text with automatic unit formatting (b/s, Kb/s, Mb/s, Gb/s).

### Connection Status
Shows whether the network is connected or disconnected with a visual indicator:
- Green background: Connected
- Red background: Disconnected

### Network Upload Graph
Real-time graph visualization of upload speeds (in Mbps). Configurable options:
- Line color and width
- Fill color
- Time period (1-60 seconds)
- Dynamic Y-axis scaling
- Toggle scaling on button press

### Network Download Graph
Real-time graph visualization of download speeds (in Mbps). Configurable options:
- Line color and width
- Fill color
- Time period (1-60 seconds)
- Dynamic Y-axis scaling
- Toggle scaling on button press

## Requirements

- Python 3.x
- psutil
- matplotlib
- Pillow
- StreamController

## Credits

Based on the [StreamController PluginTemplate](https://github.com/StreamController/PluginTemplate) and inspired by the [OSPlugin](https://github.com/StreamController/OSPlugin).

## License

MIT License - see LICENSE file for details
