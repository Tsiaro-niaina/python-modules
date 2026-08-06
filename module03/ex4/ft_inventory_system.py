#!/usr/bin/env python3
import sys

NEW_ITEM: dict[str, int] = {"magic_item": 1}


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        parts = arg.split(':', 1)
        if len(parts) != 2 or not parts[0] or not parts[1]:
            print(f"Error - invalid parameter '{arg}'")
            continue
        name, qty_str = parts
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            qty = int(qty_str)
            if (qty < 0):
                raise ValueError("Cannot be negative quantity for item")
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        inventory[name] = qty
    return (inventory)


def find_most_and_least(inventory: dict[str, int]) -> tuple[str, str]:
    items: list[str] = list(dict.keys(inventory))
    most: str = items[0]
    least: str = items[0]
    for item in items[1:]:
        if inventory[item] > inventory[most]:
            most = item
        if inventory[item] < inventory[least]:
            least = item
    return (most, least)


def ft_inventory_system() -> None:
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <item>:<quantity> ...")
        return
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parse_inventory(sys.argv[1:])
    if not inventory:
        print("No valid items found.")
        return
    print(f"Got inventory: {inventory}")
    item_list: list[str] = list(dict.keys(inventory))
    print(f"Item list: {item_list}")
    total: int = sum(dict.values(inventory))
    print(f"Total quantity of the {len(item_list)} items: {total}")
    for item in item_list:
        try:
            pct = round(inventory[item] / total * 100, 1)
            print(f"Item {item} represents {pct}%")
        except ZeroDivisionError as zd:
            print(f"No 0 item accepted: {zd}")
    most, least = find_most_and_least(inventory)
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")
    dict.update(inventory, NEW_ITEM)
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
