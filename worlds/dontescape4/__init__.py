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
    location_name_to_id = {name: code for name, code in location_table.items() if code is not None}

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
            "day1_disaster": self.options.day1_disaster.value,
            "day2_disaster": self.options.day2_disaster.value,
            "day3_disaster": self.options.day3_disaster.value,
        }