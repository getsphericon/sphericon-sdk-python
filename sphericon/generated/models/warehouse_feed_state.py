from enum import Enum

class WarehouseFeedState(str, Enum):
    Running = "running",
    Paused = "paused",

