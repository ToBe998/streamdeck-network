# Import StreamController modules
from src.backend.PluginManager.PluginBase import PluginBase
from src.backend.PluginManager.ActionHolder import ActionHolder
from src.backend.DeckManagement.InputIdentifier import Input
from src.backend.PluginManager.ActionInputSupport import ActionInputSupport

# Import actions
from .actions.NetworkUpload.NetworkUpload import NetworkUpload
from .actions.NetworkDownload.NetworkDownload import NetworkDownload
from .actions.NetworkCombined.NetworkCombined import NetworkCombined
from .actions.NetworkConnectionStatus.NetworkConnectionStatus import NetworkConnectionStatus
from .NetworkUploadGraph import NetworkUploadGraph
from .NetworkDownloadGraph import NetworkDownloadGraph
from .NetworkCombinedGraph import NetworkCombinedGraph

import sys
import os

# Add plugin to sys.paths
sys.path.append(os.path.dirname(__file__))


class NetworkPlugin(PluginBase):
    def __init__(self):
        super().__init__()

        # Upload rate action
        self.upload_holder = ActionHolder(
            plugin_base=self,
            action_base=NetworkUpload,
            action_id_suffix="NetworkUpload",
            action_name="Network Upload",
            action_support={
                Input.Key: ActionInputSupport.SUPPORTED,
                Input.Dial: ActionInputSupport.SUPPORTED,
                Input.Touchscreen: ActionInputSupport.UNSUPPORTED
            }
        )
        self.add_action_holder(self.upload_holder)

        # Download rate action
        self.download_holder = ActionHolder(
            plugin_base=self,
            action_base=NetworkDownload,
            action_id_suffix="NetworkDownload",
            action_name="Network Download",
            action_support={
                Input.Key: ActionInputSupport.SUPPORTED,
                Input.Dial: ActionInputSupport.SUPPORTED,
                Input.Touchscreen: ActionInputSupport.UNSUPPORTED
            }
        )
        self.add_action_holder(self.download_holder)

        # Combined upload/download rate action
        self.combined_holder = ActionHolder(
            plugin_base=self,
            action_base=NetworkCombined,
            action_id_suffix="NetworkCombined",
            action_name="Network Combined",
            action_support={
                Input.Key: ActionInputSupport.SUPPORTED,
                Input.Dial: ActionInputSupport.SUPPORTED,
                Input.Touchscreen: ActionInputSupport.UNSUPPORTED
            }
        )
        self.add_action_holder(self.combined_holder)

        # Connection status action
        self.connection_status_holder = ActionHolder(
            plugin_base=self,
            action_base=NetworkConnectionStatus,
            action_id_suffix="ConnectionStatus",
            action_name="Connection Status",
            action_support={
                Input.Key: ActionInputSupport.SUPPORTED,
                Input.Dial: ActionInputSupport.SUPPORTED,
                Input.Touchscreen: ActionInputSupport.UNSUPPORTED
            }
        )
        self.add_action_holder(self.connection_status_holder)

        # Upload graph action
        self.upload_graph_holder = ActionHolder(
            plugin_base=self,
            action_base=NetworkUploadGraph,
            action_id_suffix="NetworkUploadGraph",
            action_name="Network Upload Graph",
            action_support={
                Input.Key: ActionInputSupport.SUPPORTED,
                Input.Dial: ActionInputSupport.SUPPORTED,
                Input.Touchscreen: ActionInputSupport.UNSUPPORTED
            }
        )
        self.add_action_holder(self.upload_graph_holder)

        # Download graph action
        self.download_graph_holder = ActionHolder(
            plugin_base=self,
            action_base=NetworkDownloadGraph,
            action_id_suffix="NetworkDownloadGraph",
            action_name="Network Download Graph",
            action_support={
                Input.Key: ActionInputSupport.SUPPORTED,
                Input.Dial: ActionInputSupport.SUPPORTED,
                Input.Touchscreen: ActionInputSupport.UNSUPPORTED
            }
        )
        self.add_action_holder(self.download_graph_holder)

        # Combined graph action
        self.combined_graph_holder = ActionHolder(
            plugin_base=self,
            action_base=NetworkCombinedGraph,
            action_id_suffix="NetworkCombinedGraph",
            action_name="Network Combined Graph",
            action_support={
                Input.Key: ActionInputSupport.SUPPORTED,
                Input.Dial: ActionInputSupport.SUPPORTED,
                Input.Touchscreen: ActionInputSupport.UNSUPPORTED
            }
        )
        self.add_action_holder(self.combined_graph_holder)

        # Register plugin
        self.register(
            plugin_name="Network",
            github_repo="https://github.com/StreamController/NetworkPlugin",
            plugin_version="1.0.0",
            app_version="1.0.0-alpha"
        )
