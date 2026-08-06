#!/usr/bin/env python3

import time
from collections.abc import Callable
from functools import wraps
from typing import Any


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        param_names = func.__code__.co_varnames[:func.__code__.co_argcount]

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if "power" in kwargs:
                power = kwargs["power"]
            elif "power" in param_names:
                index = param_names.index("power")
                power = args[index] if index < len(args) else None
            else:
                power = None
            if isinstance(power, (int, float)) and power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable[..., Any]:
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print(
                            f"Spell failed, retrying... "
                            f"(attempt {attempt}/{max_attempts})"
                        )
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        valid_chars = all(
                char.isalpha() or char == " "
                for char in name
            )

        return len(name) >= 3 and valid_chars

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


@spell_timer
def fireball(target: str, power: int) -> str:
    time.sleep(0.5)
    return "Fireball cast!"


@retry_spell(max_attempts=3)
def cursed_spell(target: str, power: int) -> str:
    raise ValueError("The spell backfired!")


@retry_spell(max_attempts=3)
def orc_battlecry(target: str, power: int) -> str:
    return "Waaaaaaagh spelled !"


def decorator_mastery() -> None:
    print("Testing spell timer...")
    result = fireball("Dragon", 50)
    print(f"Result: {result}")
    print()

    print("Testing retrying spell...")
    print(cursed_spell("Dragon", 50))
    print(orc_battlecry("Orc", 50))
    print()

    print("Testing MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("X1"))
    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Lightning", 5))


if __name__ == "__main__":
    decorator_mastery()
