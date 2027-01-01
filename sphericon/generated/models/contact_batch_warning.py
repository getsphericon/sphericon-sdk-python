from enum import Enum

class ContactBatchWarning(str, Enum):
    Disposable_email = "disposable_email",
    Role_email = "role_email",
    Email_typo = "email_typo",
    Consent_time_in_future = "consent_time_in_future",
    Keys_name_two_contacts = "keys_name_two_contacts",
    Phone_consent_not_carried = "phone_consent_not_carried",
    Email_not_verified = "email_not_verified",

