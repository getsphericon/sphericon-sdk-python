from enum import Enum

class WarehouseFeedTableName(str, Enum):
    Events = "events",
    Contacts = "contacts",
    Tags = "tags",
    Orders = "orders",
    Order_movements = "order_movements",
    Broadcasts = "broadcasts",
    Automations = "automations",
    Ad_spend = "ad_spend",

