from enum import Enum

class ContactCreateWarning(str, Enum):
    Email_not_verified = "email_not_verified",
    Email_typo = "email_typo",

