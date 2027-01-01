from enum import Enum

class AdSpendOrigin(str, Enum):
    File = "file",
    Api = "api",
    Manual = "manual",
    Connection = "connection",

