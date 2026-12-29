from enum import Enum

class OrganizationGrantedRole(str, Enum):
    Member = "member",
    Admin = "admin",

