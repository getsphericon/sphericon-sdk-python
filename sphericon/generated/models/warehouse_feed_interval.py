from enum import Enum

class WarehouseFeedInterval(str, Enum):
    ThreeZerom = "30m",
    Oneh = "1h",
    Threeh = "3h",
    Sixh = "6h",
    OneTwoh = "12h",
    TwoFourh = "24h",

