from enum import Enum

class AnalyticsResultChannelName(str, Enum):
    Email = "email",
    Telegram = "telegram",
    Sms = "sms",
    Whatsapp = "whatsapp",

