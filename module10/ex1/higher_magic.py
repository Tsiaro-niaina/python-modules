#!/usr/bin/env python3

from collections.abc import Callable
from typing import Any


def spell_combiner(spell1: Callable[[str, int], str],
                   spell2: Callable[[str, int], str]
                   ) -> Callable[[str, int], tuple[str, str]]:
    def combined(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return combined


def power_amplifier(base_spell: Callable[[str, int], str],
                    multiplier: int
                    ) -> Callable[[str, int], str]:
    def amplified_spell(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified_spell


def conditional_caster(condition: Callable[[str, int], Any],
                       spell: Callable[[str, int], Any]
                       ) -> Callable[[str, int], Any]:
    def guarded_spell(target: str, power: int) -> Any:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return guarded_spell


def spell_sequence(spells: list[Callable[[Any, Any], Any]]
                   ) -> Callable[[Any, Any], Any]:
    def cast_sequence(target: str, power: int) -> list[Any]:
        return [spell(target, power) for spell in spells]
    return cast_sequence


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} with {power}"


def heal(target: str, power: int) -> str:
    return f"Heal {target} with {power}"


def is_powerfull(target: str, power: int) -> bool:
    required_power = {
        "Dragon": 50,
        "Boss": 100,
        "Goblin": 5,
        "Orc": 15
    }
    min_required = required_power.get(target, 20)
    return power >= min_required


def power_reading(target: str, power: int) -> str:
    return f"[{target.upper()}] Measured mana level: {power} MP"


def higher_magic() -> None:
    print()
    print("Testing spell combiner...")
    combine = spell_combiner(fireball, heal)
    power = 20
    result = combine("Dragon", power)
    print(f"Combined spell result: {result[0]}, {result[1]}")
    print()

    print("Testing power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    power_verify = power_amplifier(power_reading, 3)
    original = 10
    amplified = power_verify("Dragon", original)
    print(f"Original: {original}, Amplified: {amplified}")
    print(mega_fireball("Dragon", original))
    print()

    print("Testing condition cast...")
    guarded_fireball = conditional_caster(is_powerfull, fireball)
    print(f"power = {power} -> {guarded_fireball('Orc', power)}")
    test = 5
    print(f"power = {test} -> {guarded_fireball('Dragon', test)}")
    print()

    print("Testing spell sequence...")
    sequence = spell_sequence([fireball, heal, fireball])
    for result in sequence("Dragon", 20):
        print(f"-{result}")


if __name__ == "__main__":
    higher_magic()
