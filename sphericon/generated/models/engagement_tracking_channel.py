from enum import Enum

class EngagementTrackingChannel(str, Enum):
    Email = "email",
    Telegram = "telegram",
    Sms = "sms",
    Whatsapp = "whatsapp",

