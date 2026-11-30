from dataclasses import dataclass
from Options import Choice, PerGameCommonOptions


class Day1Disaster(Choice):
    """Select which disaster occurs at the end of Day 1."""
    display_name = "Day 1 Disaster"
    option_toxic_gas = 0
    option_spiders = 1
    option_locusts = 2
    option_all = 3
    default = 0


class Day2Disaster(Choice):
    """Select which disaster occurs at the end of Day 2."""
    display_name = "Day 2 Disaster"
    option_freezing_cold = 0
    option_heatwave = 1
    option_all = 2
    default = 0


class Day3Disaster(Choice):
    """Select which disaster occurs at the end of Day 3."""
    display_name = "Day 3 Disaster"
    option_bandits = 0
    option_thunderstorm = 1
    option_all = 2
    default = 0


@dataclass
class DontEscape4Options(PerGameCommonOptions):
    day1_disaster: Day1Disaster
    day2_disaster: Day2Disaster
    day3_disaster: Day3Disaster