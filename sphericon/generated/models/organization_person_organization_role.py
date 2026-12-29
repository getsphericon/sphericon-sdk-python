from enum import Enum

class OrganizationPersonOrganizationRole(str, Enum):
    Owner = "owner",
    Billing_member = "billing_member",

