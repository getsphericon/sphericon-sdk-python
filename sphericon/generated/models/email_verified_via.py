from enum import Enum

class EmailVerifiedVia(str, Enum):
    Person = "person",
    Server = "server",
    Import_ = "import",
    Connection = "connection",

