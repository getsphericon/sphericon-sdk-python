from enum import Enum

class OrganizationInvitationSkipReason(str, Enum):
    Already_member = "already_member",
    Deactivated_member = "deactivated_member",

