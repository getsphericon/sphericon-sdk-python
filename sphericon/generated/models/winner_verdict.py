from enum import Enum

class WinnerVerdict(str, Enum):
    Picked_by_hand = "picked_by_hand",
    Significant = "significant",
    No_significant_winner = "no_significant_winner",

