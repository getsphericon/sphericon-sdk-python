from enum import Enum

class IntegrationChannel(str, Enum):
    Email = "email",
    Telegram = "telegram",
    Sms = "sms",
    Whatsapp = "whatsapp",

