from typing import Dict, Any
from worlds.AutoWorld import World
from BaseClasses import Region, Item, ItemClassification
from .Items import DontEscape4Item, item_table
from .Locations import DontEscape4Location, location_table
from .Regions import create_regions
from .Rules import set_rules
from .Options import DontEscape4Options

class DontEscape4World(World):
    """Don't Escape: 4 Archipelago World"""
    game = "Don't Escape 4"
    options_dataclass = DontEscape4Options
    options: DontEscape4Options

    item_name_to_id = {name: data.code for name, data in item_table.items() if data.code is not None}
    location_name_to_id = {name: data.code for name, data in location_table.items() if data.code is not None}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.day1_disaster = ""
        self.day2_disaster = ""
        self.day3_disaster = ""
        self.day4_disaster = ""

    def generate_early(self) -> None:
        # Randomly lock in disasters and goals based on the seed
        self.day1_disaster = self.random.choice(["bugs", "spiders", "gas"])
        self.day2_disaster = self.random.choice(["hot", "cold"])
        self.day3_disaster = self.random.choice(["bandits", "storm"])
        self.day4_disaster = self.random.choice(["air", "fuel", "both", "none"])

    def create_regions(self) -> None:
        create_regions(self.multiworld, self.player)

    def create_item(self, name: str) -> DontEscape4Item:
        data = item_table[name]
        return DontEscape4Item(name, data.classification, data.code, self.player)

    def create_items(self) -> None:
        item_pool = [
            self.create_item(name)
            for name, data in item_table.items()
            if data.code is not None
        ]
        self.multiworld.itempool += item_pool

    def set_rules(self) -> None:
        set_rules(self.multiworld, self.player)

    def fill_slot_data(self) -> Dict[str, Any]:
        return {
            "day1_disaster": self.day1_disaster,
            "day2_disaster": self.day2_disaster,
            "day3_disaster": self.day3_disaster,
            "day4_disaster": self.day4_disaster,
            "disk_requirement": self.options.disk_requirement.value,
        }