from BaseClasses import MultiWorld
from worlds.generic.Rules import set_rule

def set_rules(multiworld: MultiWorld, player: int) -> None:
    # Sub-area tool locks
    set_rule(
        multiworld.get_entrance("Crowbar Containers", player),
        lambda state: state.has("crowbar", player),
    )
    set_rule(
        multiworld.get_entrance("Sidereal Generator Door", player),
        lambda state: state.has("sidereal_id_key", player),
    )

    # Day 1 survival requirements
    set_rule(
        multiworld.get_location("Day 1 Survived", player),
        lambda state: state.has_all(
            ["crowbar", "key1", "key2", "key3", "key4", "paperclip"], player
        ),
    )

    # Day 2 survival & travel requirements
    set_rule(
        multiworld.get_location("Day 2 Survived", player),
        lambda state: state.has_all(
            ["car_battery", "ignitioncoil", "wheel", "hose", "canister_empty"], player
        ),
    )

    # Day 3 survival & Sidereal access requirements
    set_rule(
        multiworld.get_location("Day 3 Survived", player),
        lambda state: state.has_all(
            ["sledge_handle", "sledge_head", "sidereal_id_key", "outpost_card"], player
        ),
    )

    # Day 4 Moon Escape requirements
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