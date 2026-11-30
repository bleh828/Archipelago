from typing import Dict
from worlds.AutoWorld import World
from .Items import DontEscape4Item, item_table
from .Locations import location_table
from .Regions import create_regions
from .Rules import set_rules

class DontEscape4World(World):
    game: str = "Don't Escape: 4"

    item_name_to_id: Dict[str, int] = {
        name: data.code for name, data in item_table.items() if data.code is not None
    }
    location_name_to_id: Dict[str, int] = {
        name: code for name, code in location_table.items() if code is not None
    }

    def create_item(self, name: str) -> DontEscape4Item:
        data = item_table[name]
        return DontEscape4Item(name, data.classification, data.code, self.player)

    def create_items(self) -> None:
        for item_name, data in item_table.items():
            if data.code is not None:
                self.multiworld.itempool.append(self.create_item(item_name))

    def create_regions(self) -> None:
        create_regions(self.multiworld, self.player)

    def set_rules(self) -> None:
        set_rules(self.multiworld, self.player)