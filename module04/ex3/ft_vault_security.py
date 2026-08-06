#!/usr/bin/env python3

def secure_archive(
    filename: str,
    mode: str = "read",
    content: str = ""
) -> tuple[bool, str]:
    try:
        if mode == "read":
            with open(filename) as f:
                file = f.read()
            print (f.closed)
            return (True, file)
        else:
            with open(filename, "w") as f:
                f.write(content)
            return (True, "Content successfully written to file")
    except (FileNotFoundError, PermissionError) as e:
        return (False, f"{e}")


def ft_vault_security() -> None:
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/shadow"))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    result = secure_archive("ancient_fragment.txt")
    print(result)
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_fragment.txt", "write", result[1]))


if __name__ == "__main__":
    ft_vault_security()
