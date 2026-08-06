#!/usr/bin/env python3

import typing
from abc import ABC, abstractmethod
from ex0.creature import Creature
from ex1.capability import HealCapability, TransformCapability


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: typing.Any) -> bool:
        ...

    @abstractmethod
    def act(self, creature: typing.Any) -> None:
        ...


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise ValueError(f"Invalid Creature"
                             f"'{creature.__class__.__name__}'"
                             f" for this normal strategy")
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature | TransformCapability) -> bool:
        return isinstance(creature, Creature) and\
            isinstance(creature, TransformCapability)

    def act(self, creature: TransformCapability) -> None:
        if not self.is_valid(creature):
            raise ValueError(f"Invalid Creature "
                             f"'{creature.__class__.__name__}'"
                             f" for this aggressive strategy")
        print(creature.transform())
        if isinstance(creature, Creature):
            print(creature.attack())
        print(creature.revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature | HealCapability) -> bool:
        return isinstance(creature, Creature) and\
            isinstance(creature, HealCapability)

    def act(self, creature: HealCapability) -> None:
        if not self.is_valid(creature):
            raise ValueError(f"Invalid Creature"
                             f"'{creature.__class__.__name__}'"
                             f" for this defensive strategy")
        if isinstance(creature, Creature):
            print(creature.attack())
        print(creature.heal())
