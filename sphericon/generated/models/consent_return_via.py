from enum import Enum

class ConsentReturnVia(str, Enum):
    Confirmation = "confirmation",
    Page = "page",
    Api = "api",
    Account = "account",
    Start = "start",
    Unblock = "unblock",

