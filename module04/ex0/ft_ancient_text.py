#!/usr/bin/env python3
import sys
from typing import IO


def ft_ancien_text() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{sys.argv[1]}'")
    f: IO[str]
    try:
        f = open(sys.argv[1])
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
        return
    try:
        print("---")
        print(f.read())
        print("---")
    except UnicodeDecodeError as ude:
        print(f"ERROR:{ude}\n")
    f.close()
    print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    ft_ancien_text()
