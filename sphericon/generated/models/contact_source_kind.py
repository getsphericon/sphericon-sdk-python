from enum import Enum

class ContactSourceKind(str, Enum):
    Paid_search = "paid_search",
    Paid_social = "paid_social",
    Paid_other = "paid_other",
    Organic_search = "organic_search",
    Organic_social = "organic_social",
    Email = "email",
    Message = "message",
    Ai_assistant = "ai_assistant",
    Referral = "referral",
    Direct = "direct",

