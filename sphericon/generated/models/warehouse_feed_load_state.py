from enum import Enum

class WarehouseFeedLoadState(str, Enum):
    First = "first",
    Following = "following",
    Again = "again",

