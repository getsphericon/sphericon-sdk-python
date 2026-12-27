from enum import Enum

class WhatsAppButtonKind(str, Enum):
    Url = "url",
    Phone_number = "phone_number",
    Quick_reply = "quick_reply",
    Other = "other",

