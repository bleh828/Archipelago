from typing import Dict, List
from BaseClasses import Region, MultiWorld, ItemClassification
from .Items import DontEscape4Item
from .Locations import DontEscape4Location, location_table

REGION_LOCATIONS: Dict[str, List[str]] = {
    # --- DAY 1 ---
    "Day 1 - Farmhouse": [
        "bandage", "ducttape", "key1", "key2", "lighter", "nails1", "nails2",
        "paperclip", "pipe", "planks1", "planks2", "straw", "tarpaulin",
        "towel_1", "towel_2",
    ],
    "Day 1 - Locked Containers": [
        "rifle_6", "wad_of_cash", "wrench",
    ],
    "Day 1 - Wasteland": [
        "canister_empty", "car_battery", "crowbar", "drone", "ignitioncoil",
        "invoices", "key3", "key4", "nails3", "nails4", "nails5", "planks3",
        "planks4", "rock", "wheel",
    ],
    "Day 1 - Toxic Gas Event": [
        "canister2_empty", "chem_glass", "chemsuit_dmg_dmg", "gas_note",
        "mask_filter",
    ],
    "Day 1 - Spiders Event": [
        "spider_note", "spiderpest1", "spiderpest2", "spiderpest3",
        "spiderpest4", "watersprayer",
    ],
    "Day 1 - Locusts Event": [
        "bug", "pest1", "pest2", "pest_note", "sonic", "sonic_remote",
        "window_net1", "window_net2", "window_net3",
    ],

    # --- DAY 2 ---
    "Day 2 - Wasteland": [
        "canopener", "deadbird", "flag", "foodcan", "gas_tank", "hook", "hose",
        "knife", "locket", "rope", "screwdriver", "shovel",
    ],
    "Day 2 - Freezing Cold Event": [
        "blanket", "blanketb", "charcoal", "coat1", "coat2", "coat3", "coat4",
        "sheet", "thermalb","gasheater_empty",
    ],
    "Day 2 - Heatwave Event": [
        "ac", "ext_cord", "fan_broken", "heat_absorber1", "heat_absorber2",
        "heat_absorber3", "water1", "water2", "water3", "water4",
        "window_foil1", "window_foil2", "window_foil3",
    ],

    # --- DAY 3 ---
    "Day 3 - Outskirts": [
        "catalyst", "maggot", "mixer_catalyst_note", "mixer_pills_note",
        "outpost_card", "pills", "poison", "rock2", "sidereal_docs",
        "sidereal_id_key", "sidereal_xero", "hammer_handle", "broken_hammer",
        "welder", "whiskey",
    ],
    "Day 3 - Hunting Cabin": [
        "board1", "board2", "board3",
    ],
    "Day 3 - Bandits Event": [
        "bear_trap_1", "bear_trap_2", "bear_trap_3", "bear_trap_4", "gun_ammo",
        "revolver_6", "rifle_ammo", "scope", "silencer", "window_bars1",
        "window_bars2", "window_bars3",
    ],
    "Day 3 - Thunderstorm Event": [
        "gloves", "stormcatcher1", "stormcatcher2", "stormcatcher3",
    ],
    "Day 3 - Sidereal Generator Room": [
        "gluegun", "moon_card", "remote", "sidereal_secrets", "vials1", "vials2",
    ],

    # --- DAY 4 ---
    "Day 4 - Sidereal Facility & Moon": [
        "air_tanks", "broom", "disc1", "disc2", "duplexer",
        "engine_calibrator", "finger", "gasket", "lioh_filter", "manifest",
        "metal_slab", "nav_chip", "noodles", "nuts_and_bolts",
        "transmission_belt", "voltmeter", "wire", "wires",
    ],
}

def add_event(region: Region, player: int, event_name: str) -> None:
    event_loc = DontEscape4Location(player, event_name, None, region)
    event_item = DontEscape4Item(event_name, ItemClassification.progression, None, player)
    event_loc.place_locked_item(event_item)
    region.locations.append(event_loc)

def create_regions(multiworld: MultiWorld, player: int) -> None:
    menu = Region("Menu", player, multiworld)
    regions: Dict[str, Region] = {"Menu": menu}

    # Create all POI and event regions and populate their locations
    assigned = set()
    for region_name, loc_names in REGION_LOCATIONS.items():
        region = Region(region_name, player, multiworld)
        for loc_name in loc_names:
            if loc_name in location_table:
                region.locations.append(
                    DontEscape4Location(player, loc_name, location_table[loc_name], region)
                )
                assigned.add(loc_name)
        regions[region_name] = region

    # Fallback: attach any new locations added later to Day 1 - Wasteland
    for loc_name, loc_id in location_table.items():
        if loc_name not in assigned and loc_id is not None:
            regions["Day 1 - Wasteland"].locations.append(
                DontEscape4Location(player, loc_name, loc_id, regions["Day 1 - Wasteland"])
            )

    # Add Day survival and Moon escape progression events
    add_event(regions["Day 1 - Wasteland"], player, "Day 1 Survived")
    add_event(regions["Day 2 - Wasteland"], player, "Day 2 Survived")
    add_event(regions["Day 3 - Outskirts"], player, "Day 3 Survived")
    add_event(regions["Day 4 - Sidereal Facility & Moon"], player, "Moon Escape")

    # Day 1 connections
    menu.connect(regions["Day 1 - Farmhouse"])
    regions["Day 1 - Farmhouse"].connect(regions["Day 1 - Wasteland"], "Leave Farmhouse")
    regions["Day 1 - Wasteland"].connect(regions["Day 1 - Locked Containers"], "Crowbar Containers")
    regions["Day 1 - Wasteland"].connect(regions["Day 1 - Toxic Gas Event"], "Day 1 Toxic Gas")
    regions["Day 1 - Wasteland"].connect(regions["Day 1 - Spiders Event"], "Day 1 Spiders")
    regions["Day 1 - Wasteland"].connect(regions["Day 1 - Locusts Event"], "Day 1 Locusts")

    # Day 2 connections
    regions["Day 1 - Wasteland"].connect(regions["Day 2 - Wasteland"], "Advance to Day 2")
    regions["Day 2 - Wasteland"].connect(regions["Day 2 - Freezing Cold Event"], "Day 2 Freezing Cold")
    regions["Day 2 - Wasteland"].connect(regions["Day 2 - Heatwave Event"], "Day 2 Heatwave")

    # Day 3 connections
    regions["Day 2 - Wasteland"].connect(regions["Day 3 - Outskirts"], "Advance to Day 3")
    regions["Day 3 - Outskirts"].connect(regions["Day 3 - Hunting Cabin"], "Hunting Cabin")
    regions["Day 3 - Outskirts"].connect(regions["Day 3 - Bandits Event"], "Day 3 Bandits")
    regions["Day 3 - Outskirts"].connect(regions["Day 3 - Thunderstorm Event"], "Day 3 Thunderstorm")
    regions["Day 3 - Outskirts"].connect(regions["Day 3 - Sidereal Generator Room"], "Sidereal Generator Door")

    # Day 4 connections
    regions["Day 3 - Outskirts"].connect(regions["Day 4 - Sidereal Facility & Moon"], "Advance to Day 4")

    multiworld.regions.extend(regions.values())