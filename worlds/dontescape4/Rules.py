from BaseClasses import MultiWorld
from worlds.generic.Rules import set_rule
from .Options import Day1Disaster, Day2Disaster, Day3Disaster


def set_rules(multiworld: MultiWorld, player: int) -> None:
    options = multiworld.worlds[player].options

    # Sub-area tool locks
    set_rule(
        multiworld.get_entrance("Crowbar Containers", player),
        lambda state: state.has("crowbar", player),
    )
    set_rule(
        multiworld.get_entrance("Sidereal Generator Door", player),
        lambda state: state.has("sidereal_id_key", player),
    )

    # --- Day 1 Survival Requirements ---
    day1_reqs = ["crowbar", "key1", "key2", "key3", "key4", "paperclip"]
    if options.day1_disaster.value in (Day1Disaster.option_toxic_gas, Day1Disaster.option_all):
        day1_reqs += ["chemsuit_dmg_dmg", "mask_filter", "canister2_empty"]
    if options.day1_disaster.value in (Day1Disaster.option_spiders, Day1Disaster.option_all):
        day1_reqs += ["watersprayer", "spiderpest1", "spiderpest2", "spiderpest3", "spiderpest4"]
    if options.day1_disaster.value in (Day1Disaster.option_locusts, Day1Disaster.option_all):
        day1_reqs += ["pest1", "pest2", "sonic", "sonic_remote"]

    set_rule(
        multiworld.get_location("Day 1 Survived", player),
        lambda state: state.has_all(day1_reqs, player),
    )

    # --- Day 2 Survival Requirements ---
    day2_reqs = ["car_battery", "ignitioncoil", "wheel", "gas_tank", "hose", "canister_empty"]
    if options.day2_disaster.value in (Day2Disaster.option_freezing_cold, Day2Disaster.option_all):
        day2_reqs += ["coat1", "coat2", "coat3", "coat4", "thermalb","gasheater_empty"]
    if options.day2_disaster.value in (Day2Disaster.option_heatwave, Day2Disaster.option_all):
        day2_reqs += ["ac", "ext_cord", "heat_absorber1", "heat_absorber2", "heat_absorber3"]

    set_rule(
        multiworld.get_location("Day 2 Survived", player),
        lambda state: state.has_all(day2_reqs, player),
    )

    # --- Day 3 Survival Requirements ---
    day3_reqs = [
        "hammer_handle", "broken_hammer", "sidereal_id_key", "outpost_card",
        "pills", "catalyst", "poison", "maggot",
    ]
    if options.day3_disaster.value in (Day3Disaster.option_thunderstorm, Day3Disaster.option_all):
        day3_reqs += ["stormcatcher1", "stormcatcher2", "stormcatcher3"]
    if options.day3_disaster.value in (Day3Disaster.option_bandits, Day3Disaster.option_all):
        day3_reqs += [
            "bear_trap_1", "bear_trap_2", "bear_trap_3", "bear_trap_4",
            "revolver_6", "gun_ammo", "rifle_6", "rifle_ammo", "scope", "silencer",
            "window_bars1", "window_bars2", "window_bars3",
            "board1", "board2", "board3",
        ]

    set_rule(
        multiworld.get_location("Day 3 Survived", player),
        lambda state: state.has_all(day3_reqs, player),
    )

    # --- Day 4 Moon Escape Requirements ---
    set_rule(
        multiworld.get_location("Moon Escape", player),
        lambda state: state.has_all(
            [
                "moon_card", "remote", "gluegun",
                "air_tanks", "disc1", "disc2", "duplexer", "engine_calibrator",
                "finger", "gasket", "lioh_filter", "metal_slab", "nav_chip",
                "nuts_and_bolts", "transmission_belt", "voltmeter", "wire", "wires",
            ],
            player,
        ),
    )

    # Day-to-day region transitions
    set_rule(
        multiworld.get_entrance("Advance to Day 2", player),
        lambda state: state.has("Day 1 Survived", player),
    )
    set_rule(
        multiworld.get_entrance("Advance to Day 3", player),
        lambda state: state.has("Day 2 Survived", player),
    )
    set_rule(
        multiworld.get_entrance("Advance to Day 4", player),
        lambda state: state.has("Day 3 Survived", player),
    )

    # Win condition
    multiworld.completion_condition[player] = lambda state: state.has("Moon Escape", player)