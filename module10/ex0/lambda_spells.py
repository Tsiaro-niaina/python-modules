#!/usr/bin/env python3

from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    try:
        return sorted(artifacts, key=lambda x: x["power"], reverse=True)
    except Exception:
        return []


def power_filter(mages: list[dict[str, Any]],
                 min_power: int) -> list[dict[str, Any]]:
    try:
        return list(filter(lambda x: x["power"] >= min_power, mages))
    except Exception:
        return []


def spell_transformer(spells: list[str]) -> list[str]:
    try:
        return list(map(lambda x: "* " + x + " *", spells))
    except Exception:
        return []

def mage_stats(mages: list[dict[str, Any]]) -> dict[str, Any]:
    if not mages:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    try:
        max_power = max(mages, key=lambda x: x["power"])["power"]
        min_power = min(mages, key=lambda x: x["power"])["power"]
        total_power = sum(map(lambda x: x["power"], mages))
        avg_power = total_power / len(mages)
    except Exception:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": round(avg_power, 2)
    }


def lambda_spells() -> None:
    artifacts = [
        {"name": "Fire Staff", "power": 91, "type": "weapon"},
        {"name": "Lightning Rod", "power": 83, "type": "relic"},
        {"name": "Crystal Orb", "power": 86, "type": "magic"},
        {"name": "Ice Wand", "power": 69, "type": "weapon"},
        {"name": "Wind Cloak", "power": 67, "type": "armor"},
        {"name": "Crystal Orb", "power": 76, "type": "accessory"},
    ]

    print()
    print("Testing artifact sorter...")
    sort = artifact_sorter(artifacts)
    if sort:
        print(
              f'{sort[0]["name"]} ({sort[0]["power"]} power) comes before'
              f' {sort[1]["name"]} ({sort[1]["power"]} power)'
              )
    print()

    print("Testing power filter...")
    filtre = power_filter(artifacts, 86)
    print(filtre)
    print()

    print("Testing spell transformer...")
    spells = ["fireball", "heal", "shield"]
    map_spell = spell_transformer(spells)
    print(*map_spell)
    print()

    print("Testing mages stats...")
    dicts = mage_stats(artifacts)
    print(dicts)


if __name__ == "__main__":
    lambda_spells()
