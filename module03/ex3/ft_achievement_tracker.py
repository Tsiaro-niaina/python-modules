#!/usr/bin/env python3
import random

ALL_ACHIEVEMENTS: list[str] = [
    "First Steps", "Speed Runner", "Survivor", "Untouchable",
    "Boss Slayer", "Master Explorer", "World Savior", "Crafting Genius",
    "Collector Supreme", "Strategist", "Unstoppable", "Sharp Mind",
    "Treasure Hunter", "Hidden Path Finder",
]

PLAYERS: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 10)
    return set(random.sample(ALL_ACHIEVEMENTS, count))


def ft_achievement_tracker() -> None:
    print("=== Achievement Tracker System ===")
    print()
    players: dict[str, set[str]] = {
        name: gen_player_achievements() for name in PLAYERS
    }
    for name, achievements in players.items():
        print(f"Player {name}: {achievements}")
    success: set[str] = set.union(*players.values())
    print()
    print(f"All distinct achievements: {success}")
    common: set[str] = set.intersection(*players.values())
    print()
    print(f"Common achievements: {common}")
    print()
    for name, achievements in players.items():
        others: list[set[str]] = [
            s for n, s in players.items() if n != name
        ]
        others_union: set[str] = set()
        for s in others:
            others_union = set.union(others_union, s)
        only: set[str] = set.difference(achievements, others_union)
        print(f"Only {name} has: {only}")
    print()
    all_possible: set[str] = set(ALL_ACHIEVEMENTS)
    for name, achievements in players.items():
        missing: set[str] = set.difference(all_possible, achievements)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    ft_achievement_tracker()
