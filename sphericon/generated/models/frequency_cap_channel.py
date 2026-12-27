from enum import Enum

class FrequencyCapChannel(str, Enum):
    Email = "email",
    Telegram = "telegram",
    Sms = "sms",
    Whatsapp = "whatsapp",

