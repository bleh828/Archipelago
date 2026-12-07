from typing import Dict, Optional, NamedTuple
from BaseClasses import Location
from .Items import item_table

class DontEscape4Location(Location):
    game: str = "Don't Escape 4"

class LocationData(NamedTuple):
    code: Optional[int]

# Automatically creates a 1-to-1 location for every item in the game
location_table: Dict[str, LocationData] = {
    item_name: LocationData(2000 + idx) 
    for idx, item_name in enumerate(item_table.keys())
}