from dataclasses import dataclass
from Options import Choice, PerGameCommonOptions

class DiskRequirement(Choice):
    """Select how many Sidereal data discs are required to finish the game."""
    display_name = "Disk Requirement"
    option_none = 0
    option_one = 1
    option_both = 2
    default = 0

@dataclass
class DontEscape4Options(PerGameCommonOptions):
    disk_requirement: DiskRequirement