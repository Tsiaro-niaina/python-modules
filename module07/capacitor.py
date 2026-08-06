#!/usr/bin/env python3

from ex1 import (
    HealingCreatureFactory,
    TransformCreatureFactory,
    HealCapability,
    TransformCapability
)


def capacitor() -> None:
    heal_creature = HealingCreatureFactory()
    transform_creature = TransformCreatureFactory()

    creature_base = heal_creature.create_base()
    creature_evolved = heal_creature.create_evolved()

    print("Testing Creature with healing capability")
    print(" base:")
    print(creature_base.describe())
    print(creature_base.attack())
    if isinstance(creature_base, HealCapability):
        print(creature_base.heal())
    print(" evolved:")
    print(creature_evolved.describe())
    print(creature_evolved.attack())
    if isinstance(creature_evolved, HealCapability):
        print(creature_evolved.heal())

    test_base = transform_creature.create_base()
    test_evolved = transform_creature.create_evolved()

    print("\nTesting Creature with transform capability")
    print(" base:")
    print(test_base.describe())
    print(test_base.attack())
    if isinstance(test_base, TransformCapability):
        print(test_base.transform())
    print(test_base.attack())
    if isinstance(test_base, TransformCapability):
        print(test_base.revert())
    print(" evolved:")
    print(test_evolved.describe())
    print(test_evolved.attack())
    if isinstance(test_evolved, TransformCapability):
        print(test_evolved.transform())
    print(test_evolved.attack())
    if isinstance(test_evolved, TransformCapability):
        print(test_evolved.revert())


if __name__ == "__main__":
    capacitor()
