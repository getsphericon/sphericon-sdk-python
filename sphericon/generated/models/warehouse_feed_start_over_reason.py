from enum import Enum

class WarehouseFeedStartOverReason(str, Enum):
    Stood_still = "stood_still",
    Database_moved = "database_moved",
    Table_missing = "table_missing",
    By_hand = "by_hand",
    Columns_gained = "columns_gained",

