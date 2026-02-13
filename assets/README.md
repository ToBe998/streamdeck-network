# Assets for Network Plugin

This directory contains assets for the Network Plugin for StreamController.

## Current Assets

Currently, the plugin uses text-based displays and generated graphs, so no custom icon assets are required.

## Adding Custom Icons

If you'd like to contribute custom icons for the actions, please follow these guidelines:

### Icon Requirements

- **Format**: PNG with transparent background
- **Size**: 72x72 pixels (will be scaled automatically)
- **Style**: Simple, clear, and consistent with StreamController's design language
- **Naming**: Use descriptive names matching action IDs

### Suggested Icons

- `network-upload.png` - Icon for upload rate action
- `network-download.png` - Icon for download rate action
- `network-combined.png` - Icon for combined rate action
- `network-status.png` - Icon for connection status action
- `network-upload-graph.png` - Icon for upload graph action
- `network-download-graph.png` - Icon for download graph action
- `network-combined-graph.png` - Icon for combined graph action

### How to Add Icons

1. Create your icon(s) following the requirements above
2. Save them to this directory
3. Reference them in the action code using:
   ```python
   self.set_media(media_path=os.path.join(self.plugin_base.PATH, "assets", "icon-name.png"))
   ```

## Contributing

Icon contributions are welcome! Please ensure they:
- Are original work or properly licensed
- Follow the design guidelines
- Are optimized for size (use PNG compression)

Submit via pull request with a description of the icons and their purpose.

