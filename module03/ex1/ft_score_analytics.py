#!/usr/bin/env python3
import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    args = sys.argv[1:]
    if len(sys.argv) == 1:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")
        return
    scores = []
    invalid = []
    for arg in args:
        try:
            scores.append(int(arg))
        except ValueError:
            invalid.append(arg)
    for inv in invalid:
        print(f"Invalid parameter: '{inv}'")
    if len(scores) == 0:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")
        return
    total_players = len(scores)
    total_scores = sum(scores)
    average_score = total_scores / total_players
    highest_score = max(scores)
    low_score = min(scores)
    score_range = highest_score - low_score
    print(f"Scores processed: {scores}")
    print(f"Total players: {total_players}")
    print(f"Total score: {total_scores}")
    print(f"Average score: {average_score}")
    print(f"High score: {highest_score}")
    print(f"Low score: {low_score}")
    print(f"Score range: {score_range}")


if __name__ == "__main__":
    ft_score_analytics()
