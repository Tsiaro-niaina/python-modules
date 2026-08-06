#!/usr/bin/env python3

import sys
from typing import IO


def read_file(filename: str) -> str:
    print(f"Accessing file '{filename}'")
    f: IO[str]
    try:
        f = open(filename)
    except (FileNotFoundError, PermissionError) as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        return ""
    try:
        content = f.read()
    except Exception as e:
        print(f"Don't try to fool me: {e}")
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
        sys.stdout.write("Enter new file name (or empty): ")
        sys.stdout.flush()
        filename = sys.stdin.readline().rstrip("\n")
        if not filename:
            print("Not saving data.")
            return
        print(f"Saving data to '{filename}'")
        f: IO[str]
        try:
            f = open(filename, "w")
        except PermissionError as e:
            sys.stderr.write(f"[STDERR] Error opening\
                file '{filename}': {e}\n")
            print("Data not saved.")
            return
        f.write(content)
        f.close()
        print(f"Data saved in file '{filename}'.")
    except (KeyboardInterrupt, EOFError):
        print("\nEnd of program")


def ft_stream_management() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    try:
        content = read_file(sys.argv[1])
        if not content:
            return
        display_content(content)
        print("Transform data:")
        new_content = putsharp(content)
        display_content(new_content)
        save_content(new_content)
    except Exception as ue:
        print(f"Don't try to fool me: {ue}")


if __name__ == "__main__":
    ft_stream_management()
