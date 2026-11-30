from BaseClasses import MultiWorld
from worlds.generic.Rules import set_rule

def set_rules(multiworld: MultiWorld, player: int) -> None:
    # Day progression gates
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

    # Tool gates (uncomment these after marking crowbar & sidereal_id_key as ItemClassification.progression in Items.py)
    # set_rule(
    #     multiworld.get_entrance("Crowbar Containers", player),
    #     lambda state: state.has("crowbar", player),
    # )
    # set_rule(
    #     multiworld.get_entrance("Sidereal Generator Door", player),
    #     lambda state: state.has("sidereal_id_key", player),
    # )

    # Win condition
    multiworld.completion_condition[player] = lambda state: state.has("Moon Escape", player)