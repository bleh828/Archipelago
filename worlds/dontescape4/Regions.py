from typing import Dict
from BaseClasses import Region, MultiWorld
from .Locations import DontEscape4Location, location_table

def create_regions(multiworld: MultiWorld, player: int) -> None:
    menu = Region("Menu", player, multiworld)
    
    day1 = Region("Day 1", player, multiworld)
    day2 = Region("Day 2", player, multiworld)
    day3 = Region("Day 3", player, multiworld)
    day4 = Region("Day 4", player, multiworld)
    moon = Region("Moon", player, multiworld)

    regions = {"Menu": menu, "Day 1": day1, "Day 2": day2, "Day 3": day3, "Day 4": day4, "Moon": moon}

    # Explicit locations mapped to Day 2, Day 3, Day 4, and Moon
    moon_locs = ["moon_card"]
    
    day4_locs = [
        "gloves", "key3", "mixer_pills_note", "mixer_catalyst_note", "remote", "outpost_card", 
        "welder", "duplexer", "manifest", "gasket", "voltmeter", "nuts_and_bolts", "nav_chip", 
        "noodles", "air_tanks", "wires", "vials1", "vials2", "pills", "catalyst", "finger", 
        "fingerprint", "metal_slab", "engine_calibrator", "lioh_filter", "transmission_belt", "gluegun"
    ]
    
    day3_locs = [
        "key4", "oil", "poison", "rock2", "silencer", "sidereal_docs", "bear_trap_3", "bear_trap_4", 
        "whiskey", "scope", "food_bag", "broom", "board1", "board2", "board3", "tarpaulin", "wire", 
        "canister2_empty", "revolver_0", "gun_ammo", "rifle_ammo", "disc2", "sidereal_xero", 
        "disc1", "sidereal_secrets"
    ]
    
    day2_locs = [
        "ext_cord", "screwdriver", "water3", "water4", "coat1", "coat2", "coat3", "coat4", "bandage", 
        "thermalb", "blanket", "blanketb", "rope", "flag", "gasheater_empty", "foodcan", "heat_absorber1", 
        "heat_absorber2", "heat_absorber3", "heater_broken", "ac", "fan_broken", "gas_tank", "hook", 
        "hose", "deadbird", "knife", "water1", "water2", "shovel"
    ]

    # Assign locations to their respective regions
    for loc_name in location_table.keys():
        if loc_name in moon_locs:
            region = moon
        elif loc_name in day4_locs:
            region = day4
        elif loc_name in day3_locs:
            region = day3
        elif loc_name in day2_locs:
            region = day2
        else:
            region = day1 # Everything else (e.g. key2, lighter, locket, crowbar, etc.) goes to Day 1

        region.locations.append(DontEscape4Location(player, loc_name, location_table[loc_name].code, region))
    
    # Connect Regions
    menu.connect(day1)
    day1.connect(day2, "Advance to Day 2")
    day2.connect(day3, "Advance to Day 3")
    day3.connect(day4, "Advance to Day 4")
    day4.connect(moon, "Advance to Moon")

    multiworld.regions.extend(regions.values())