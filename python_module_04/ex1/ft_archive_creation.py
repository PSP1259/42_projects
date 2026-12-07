import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")

    try:
        file: typing.IO[str] = open(sys.argv[1], "r")
        content: str = file.read()
        print("---")
        print(content.rstrip("\n"))
        print("---")
        file.close()
        print(f"File '{sys.argv[1]}' closed.")
    except OSError as err:
        print(f"Error opening file '{sys.argv[1]}': {err}")
        return

    print("Transform data:")
    lines: list[str] = content.splitlines()
    transformed_lines: list[str] = []
    for line in lines:
        transformed_lines.append(line + "#")
    transformed: str = "\n".join(transformed_lines)

    print("---")
    print(transformed)
    print("---")

    new_file: str = input("Enter new file name (or empty): ")
    if new_file == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_file}'")
    try:
        out_file: typing.IO[str] = open(new_file, "w")
        out_file.write(transformed + "\n")
        out_file.close()
        print(f"Data saved in file '{new_file}'.")
    except OSError as err:
        print(f"Error opening file '{new_file}': {err}")


if __name__ == "__main__":
    main()
