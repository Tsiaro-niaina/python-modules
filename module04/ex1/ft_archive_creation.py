#!/usr/bin/env python3
import sys
from typing import IO


def read_file(filename: str) -> str:
    print(f"Accessing file '{filename}'")
    f: IO[str]
    try:
        f = open(filename)
    except (FileNotFoundError, PermissionError) as e:
        print(f"Error opening file '{filename}': {e}")
        return ""
    try:
        content = f.read()
    except Exception as ue:
        print(f"Don't try to fool me: {ue}")
        return ""
    f.close()
    print(f"File '{filename}' closed.")
    return content


def display_content(content: str) -> None:
    print("---")
    print(content)
    print("---")


def putsharp(content: str) -> str:
    result = ""
    for char in content:
        if char == "\n":
            result += "#\n"
        else:
            result += char
    if content and content[-1] != "\n":
        result += "#"
    return result


def save_content(content: str) -> None:
    try:
        filename = input("Enter new file name (or empty): ")
        if not filename:
            print("Not saving data.")
            return
        print(f"Saving data to '{filename}'")
        f: IO[str]
        try:
            f = open(filename, "w")
        except PermissionError as e:
            print(f"Error saving file '{filename}': {e}")
            return
        f.write(content)
        f.close()
        print(f"Data saved in file '{filename}'.")
    except (KeyboardInterrupt, EOFError):
        print("\nEnd of program")


def ft_archive_creation() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    content = read_file(sys.argv[1])
    if not content:
        return
    display_content(content)
    print("Transform data:")
    new_content = putsharp(content)
    display_content(new_content)
    save_content(new_content)


if __name__ == "__main__":
    ft_archive_creation()
