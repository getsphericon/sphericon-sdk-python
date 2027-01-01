from enum import Enum

class SyncRunKind(str, Enum):
    Import_ = "import",
    Reconciliation = "reconciliation",
    Warehouse_feed = "warehouse_feed",
    Ad_spend = "ad_spend",

