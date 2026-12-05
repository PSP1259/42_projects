import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{sys.argv[1]}'")

    try:
        file: typing.IO[str] = open(sys.argv[1], "r")
        content: str = file.read()
        print("---\n")
        print(f"{content}")
        print("---")
        file.close()
        print(f"File {sys.argv[1]} closed.")
    except OSError as err:
        print(f"Error opening file '{sys.argv[1]}': {err}")


if __name__ == "__main__":
    main()
