from BaseClasses import MultiWorld
from worlds.generic.Rules import set_rule
from .Options import DiskRequirement

def set_rules(multiworld: MultiWorld, player: int) -> None:
    world = multiworld.worlds[player]
    options = world.options

    def loc_rule(loc_name, rule):
        set_rule(multiworld.get_location(loc_name, player), rule)

    # --- Day 1 Location Subtitles ---
    loc_rule("ignitioncoil", lambda state: state.has("wrench", player))
    loc_rule("wheel", lambda state: state.has("wrench", player))
    
    for item in ["planks1", "planks2", "planks3", "planks4", "nails1", "nails2", "nails3", "nails4"]:
        loc_rule(item, lambda state: state.has("hammer_handle", player) and state.has("broken_hammer", player))
        
    for item in ["pest1", "pest2", "spiderpest1", "spiderpest2", "spiderpest3", "spiderpest4", "chemsuit_dmg_dmg", "ducttape", "gas_note", "spider_note", "pest_note", "chem_glass", "sonic", "bear_trap_1", "bear_trap_2"]:
        loc_rule(item, lambda state: state.has("crowbar", player) or state.has("paperclip", player))

    # --- Day 2 Location Subtitles ---
    for item in ["gas_tank", "hook", "hose"]:
        loc_rule(item, lambda state: state.has("wrench", player))
    
    loc_rule("deadbird", lambda state: state.has_all(["hook", "rope"], player))
    loc_rule("knife", lambda state: state.has("crowbar", player) or state.has("paperclip", player))
    
    for item in ["water1", "water2"]:
        loc_rule(item, lambda state: state.has("crowbar", player) or state.has("wrench", player))
        
    loc_rule("shovel", lambda state: state.has("locket", player) or state.has("key4", player))

    # --- Day 3 Location Subtitles ---
    loc_rule("wire", lambda state: state.has("wrench", player) and (state.has("canister_empty", player) or state.has("canister2_empty", player)))
    loc_rule("canister2_empty", lambda state: state.has("rifle_6", player) or (state.has("revolver_0", player) and state.has("gun_ammo", player)))
    
    for item in ["stormcatcher1", "stormcatcher2", "stormcatcher3"]:
        loc_rule(item, lambda state: state.has_all(["whiskey", "bandage", "revolver_0", "gun_ammo"], player))

    for item in ["revolver_0", "gun_ammo", "rifle_ammo"]:
        loc_rule(item, lambda state: state.has("shovel", player))
        
    for item in ["disc2", "sidereal_xero"]:
        loc_rule(item, lambda state: state.has("foodcan", player) and (state.has("knife", player) or state.has("screwdriver", player)))
        
    for item in ["disc1", "sidereal_secrets"]:
        loc_rule(item, lambda state: state.has_all(["locket", "sheet", "shovel"], player))

    # --- Day 4 Location Subtitles ---
    loc_rule("welder", lambda state: state.has_all(["gloves", "rope", "hook"], player))
    loc_rule("duplexer", lambda state: state.has("outpost_card", player))
    loc_rule("manifest", lambda state: state.has_all(["duplexer", "shovel"], player))
    
    for item in ["gasket", "voltmeter", "nuts_and_bolts", "nav_chip", "noodles", "air_tanks", "wires"]:
        loc_rule(item, lambda state: state.has_all(["duplexer", "crowbar", "shovel"], player))
        
    for item in ["vials1", "vials2"]:
        loc_rule(item, lambda state: state.has("key3", player))
        
    loc_rule("pills", lambda state: state.has_all(["key3", "vials1", "vials2", "mixer_pills_note"], player))
    loc_rule("catalyst", lambda state: state.has_all(["key3", "vials1", "vials2", "mixer_catalyst_note"], player))
    loc_rule("finger", lambda state: state.has("knife", player))
    loc_rule("fingerprint", lambda state: state.has_all(["remote", "screwdriver", "gluegun"], player))
    loc_rule("metal_slab", lambda state: state.has("screwdriver", player))
    
    for item in ["engine_calibrator", "lioh_filter"]:
        loc_rule(item, lambda state: state.has("finger", player) or state.has("fingerprint", player))
        
    loc_rule("transmission_belt", lambda state: state.has("wrench", player))
    loc_rule("gluegun", lambda state: state.has("transmission_belt", player))

    # --- Region Progression Logic (Disaster Survival) ---
    def can_survive_day1(state):
        d1 = world.day1_disaster
        bugs = state.has_all(["window_foil1", "window_foil2", "window_foil3", "ducttape", "wrench", "pest1", "pest2", "sonic_remote", "sonic", "pest_note", "bug"], player) and (state.has("canister_empty", player) or state.has("canister2_empty", player))
        spiders = state.has_all(["window_bars1", "rock", "window_bars2", "window_bars3", "ducttape", "spider_note", "spiderpest1", "spiderpest2", "spiderpest3", "spiderpest4", "hammer_handle", "broken_hammer", "wrench", "bear_trap_1", "bear_trap_2"], player) and (state.has("canister_empty", player) or state.has("canister2_empty", player)) and state.has_any({"nails1", "nails2", "nails3", "nails4"}, player)
        gas = state.has_all(["window_foil1", "window_foil2", "window_foil3", "ducttape", "towel_1", "towel_2", "wrench", "gas_note", "mask_filter", "drone", "chemsuit_dmg_dmg", "chem_glass", "crowbar"], player) and (state.has("canister_empty", player) or state.has("canister2_empty", player))
        
        if d1 == "bugs": return bugs
        elif d1 == "spiders": return spiders
        elif d1 == "gas": return gas
        return False

    set_rule(multiworld.get_entrance("Advance to Day 2", player), can_survive_day1)

    def can_survive_day2(state):
        d2 = world.day2_disaster
        hot_base = state.has_all(["water1", "water2", "water3", "water4", "fan_broken", "screwdriver", "ext_cord", "hammer_handle", "broken_hammer", "wrench", "heat_absorber1", "heat_absorber2", "heat_absorber3"], player) and (state.has("canister_empty", player) or state.has("canister2_empty", player))
        hot_cover = state.has("flag", player) or state.has("thermalb", player) or state.has("blanket", player) or state.has("blanketb", player)
        hot_cave = state.has_all(["rope", "hook"], player)
        hot_house = state.has_all(["flag", "thermalb", "blanket", "blanketb"], player)
        hot = hot_base and hot_cover and (hot_cave or hot_house)
        
        cold = state.has_all(["planks1", "planks2", "planks3", "planks4", "charcoal", "lighter", "wad_of_cash", "blanket", "blanketb", "flag", "thermalb", "rope", "hook", "heater_broken", "screwdriver", "gasheater_empty", "gas_tank", "wrench", "coat1", "coat2", "coat3", "coat4", "ext_cord", "invoices"], player) and (state.has("canister_empty", player) or state.has("canister2_empty", player)) and (state.has("gas_note", player) or state.has("bug", player) or state.has("spider_note", player))
        
        if d2 == "hot": return hot
        elif d2 == "cold": return cold
        return False

    set_rule(multiworld.get_entrance("Advance to Day 3", player), can_survive_day2)

    def can_survive_day3(state):
        d3 = world.day3_disaster
        bandits = state.has_all(["hammer_handle", "broken_hammer", "whiskey", "bear_trap_1", "bear_trap_2", "bear_trap_3", "bear_trap_4", "rifle_6", "scope", "silencer", "revolver_0", "gun_ammo", "rifle_ammo"], player) and state.has_any({"nails1", "nails2", "nails3", "nails4"}, player) and state.has_any({"window_bars1", "window_bars2", "window_bars3"}, player) and (state.has("oil", player) or state.has_any({"water1", "water2", "water3", "water4"}, player)) and (state.has("poison", player) or state.has("wrench", player))
        storm = state.has_all(["tarpaulin", "board1", "board2", "board3", "wire", "shovel", "stormcatcher1", "stormcatcher2", "stormcatcher3", "bandage", "whiskey", "revolver_0", "gun_ammo", "broom", "ext_cord", "ducttape", "wrench"], player) and state.has_all(["nails1", "nails2", "nails3"], player) and (state.has("canister_empty", player) or state.has("canister2_empty", player))
        
        if d3 == "bandits": return bandits
        elif d3 == "storm": return storm
        return False

    set_rule(multiworld.get_entrance("Advance to Day 4", player), can_survive_day3)

    # --- Day 4 Survival & Win Condition ---
    def can_survive_day4(state):
        d4 = world.day4_disaster
        fuel_reqs = ["transmission_belt", "outpost_card", "welder", "metal_slab", "engine_calibrator", "catalyst", "nav_chip"]
        air_reqs = ["lioh_filter", "air_tanks", "pills", "transmission_belt", "outpost_card", "welder", "metal_slab"]
        
        if d4 in ["fuel", "both"] and not state.has_all(fuel_reqs, player):
            return False
        if d4 in ["air", "both"] and not state.has_all(air_reqs, player):
            return False
            
        return True

    def can_win(state):
        if not can_survive_day4(state):
            return False
            
        if not state.has("moon_card", player):
            return False
            
        disk_req = options.disk_requirement.value
        if disk_req == DiskRequirement.option_one:
            return state.has("disc1", player) or state.has("disc2", player)
        elif disk_req == DiskRequirement.option_both:
            return state.has_all(["disc1", "disc2"], player)
            
        return True

    set_rule(multiworld.get_entrance("Advance to Moon", player), can_survive_day4)
    multiworld.completion_condition[player] = can_win