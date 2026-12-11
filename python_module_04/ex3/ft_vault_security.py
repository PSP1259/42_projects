def secure_archive(
    filename: str,
    action: str = "read",
    content: str = "",
) -> tuple[bool, str]:
    try:
        if action == "read":
            with open(filename, "r") as file:
                return (True, file.read())

        if action == "write":
            with open(filename, "w") as file:
                file.write(content)
            return (True, "Content successfully written to file")

        return (False, f"Invalid action: '{action}'")

    except OSError as err:
        return (False, str(err))


def main() -> None:
    print("Using 'secure_archive' to read from a nonexistent file:")
    res_missing: tuple[bool, str] = secure_archive(
        "/not/existing/file", "read"
    )
    print(res_missing, "\n")

    print("Using 'secure_archive' to read from an inaccessible file:")
    res_denied: tuple[bool, str] = secure_archive("/etc/master.passwd", "read")
    print(res_denied, "\n")

    print("Using 'secure_archive' to read from a regular file:")
    res_read: tuple[bool, str] = secure_archive("ancient_fragment.txt", "read")
    print(res_read, "\n")

    print("Using 'secure_archive' to write previous content to a new file:")
    res_write: tuple[bool, str] = secure_archive(
        "new_fragment.txt", "write", res_read[1]
    )
    print(res_write, "\n")


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")
    main()
