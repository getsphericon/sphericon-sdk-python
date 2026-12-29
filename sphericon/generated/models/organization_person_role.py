from enum import Enum

class OrganizationPersonRole(str, Enum):
    Member = "member",
    Admin = "admin",
    Owner = "owner",

