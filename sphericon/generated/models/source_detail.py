from enum import Enum

class SourceDetail(str, Enum):
    CampaignId = "campaignId",
    CampaignName = "campaignName",
    UtmSource = "utmSource",
    UtmMedium = "utmMedium",
    UtmTerm = "utmTerm",
    UtmContent = "utmContent",
    Referrer = "referrer",

