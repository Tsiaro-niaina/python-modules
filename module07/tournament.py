#!/usr/bin/env python3

from typing import TypeAlias

from ex0 import (
    FlameFactory,
    Aquafactory,
    CreatureFactory
)
from ex1 import (
    HealingCreatureFactory,
    TransformCreatureFactory
)
from ex2 import (
    BattleStrategy,
    NormalStrategy,
    AggressiveStrategy,
    DefensiveStrategy
)

Opponent: TypeAlias = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        first_factory, first_strategy = opponents[i]
        for j in range(i + 1, len(opponents)):
            second_factory, second_strategy = opponents[j]
            first_creature = first_factory.create_base()
            second_creature = second_factory.create_base()

            print("\n* Battle *")
            print(first_creature.describe())
            print(" vs.")
            print(second_creature.describe())
            print(" now fight!")
            try:
                first_strategy.act(first_creature)
                second_strategy.act(second_creature)
            except Exception as e:
                print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    flame_Factory = FlameFactory()
    aqua_Factory = Aquafactory()

    transform_Factory = TransformCreatureFactory()
    heal_Factory = HealingCreatureFactory()

    normal_strategy = NormalStrategy()
    aggressive_strategy = AggressiveStrategy()
    defensive_strategy = DefensiveStrategy()

    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Healing+Defensive) ]")
    battle([(flame_Factory, normal_strategy),
            (heal_Factory, defensive_strategy)])

    print("\nTournament 1 (error)")
    print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle([(flame_Factory, aggressive_strategy),
            (heal_Factory, defensive_strategy)])

    print("\nTournament 2 (multiple)")
    print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle([(aqua_Factory, normal_strategy),
            (heal_Factory, defensive_strategy),
            (transform_Factory, aggressive_strategy)])
