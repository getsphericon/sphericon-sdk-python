from enum import Enum

class ConnectionStatus(str, Enum):
    Paused = "paused",
    Settings_unusable = "settings_unusable",
    Provider_stopped = "provider_stopped",
    Provider_refused = "provider_refused",
    Needs_attention = "needs_attention",
    Needs_setup = "needs_setup",
    Working = "working",

