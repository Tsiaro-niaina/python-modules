#!/usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            coords = input("Enter new coordinates as"
                           "floats in format 'x,y,z':")
            parts: list[str] = [p.strip() for p in coords.split(",")]
            try:
                a, b, c = parts
            except ValueError:
                print("Invalid syntax")
                continue
            try:
                x, y, z = float(a), float(b), float(c)
                return (x, y, z)
            except ValueError as e:
                for p in parts:
                    try:
                        float(p)
                    except ValueError:
                        print(f"Error on parameter '{p}': {e}")
                        break
                continue
        except KeyboardInterrupt:
            print("\nEnter valid data instead of ctrl+c")


def distance_to_center(pos: tuple[float, float, float]) -> float:
    x, y, z = pos
    return math.sqrt(x**2 + y**2 + z**2)


def distance_between(
    pos1: tuple[float, float, float],
    pos2: tuple[float, float, float]
) -> float:
    x1, y1, z1 = pos1
    x2, y2, z2 = pos2
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    print(f"Distance to center: {distance_to_center(pos1):.4f}")
    print()
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    print(f"Distance between the 2 sets of "
          f"coordinates: {distance_between(pos1, pos2):.4f}")


if __name__ == "__main__":
    try:
        ft_coordinate_system()
    except EOFError:
        print("EOFError\n")
