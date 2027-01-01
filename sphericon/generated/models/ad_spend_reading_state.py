from enum import Enum

class AdSpendReadingState(str, Enum):
    History = "history",
    Following = "following",
    Overlap = "overlap",
    Paused = "paused",

