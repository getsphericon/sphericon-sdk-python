from enum import Enum

class ReviewWarningCode(str, Enum):
    Content = "content",
    Send_cap = "send_cap",
    Provider_limit = "provider_limit",
    Volume_jump = "volume_jump",
    Split_test_variants = "split_test_variants",

