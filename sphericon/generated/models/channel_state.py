from enum import Enum

class ChannelState(str, Enum):
    None_ = "none",
    May_receive = "may_receive",
    Needs_confirmation = "needs_confirmation",
    Not_verified = "not_verified",
    Opted_out = "opted_out",
    Suppressed = "suppressed",

