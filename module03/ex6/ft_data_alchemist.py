#!/usr/bin/env python3
import random


def ft_data_alchemist() -> None:
    players = [
        "Alice", "bob", "Charlie", "dylan", "Emma",
        "Gregory", "john", "kevin", "Liam"
    ]
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {players}")
    cap = [player.capitalize() for player in players]
    print(f"New list with all names capitalized: {cap}")
    is_cap = [play for play in players if play == play.capitalize()]
    print(f"New list of capitalized names only: {is_cap}")
    scores_dict = {players: random.randint(0, 1000)
                   for players in cap}
    print(f"\nScore dict: {scores_dict}")
    average = round(sum(scores_dict.values()) / len(scores_dict), 2)
    print(f"Score average is {average}")
    is_high = {high_score: scores_dict[high_score]
               for high_score in scores_dict
               if scores_dict[high_score] > average}
    print(f"High scores: {is_high}")


if __name__ == "__main__":
    ft_data_alchemist()
