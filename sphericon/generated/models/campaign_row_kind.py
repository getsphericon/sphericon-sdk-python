from enum import Enum

class CampaignRowKind(str, Enum):
    Campaign = "campaign",
    Spend_without_visits = "spend_without_visits",
    Visits_without_campaign = "visits_without_campaign",
    Orders_without_source = "orders_without_source",

