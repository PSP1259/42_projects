import sys


def main() -> None:
    scores: list[int] = []

    for arg in sys.argv[1:]:
        try:
            value = int(arg)
            scores.append(value)
        except ValueError:
            print(f"Invalid parameter: '{arg}'")

    if len(scores) > 0:
        print("Scores processed:", scores)
        print("Total players:", len(scores))
        print("Total score:", sum(scores))
        print("Average score:", sum(scores) / len(scores))
        print("High score:", max(scores))
        print("Low score:", min(scores))
        print("Score range:", max(scores) - min(scores))
    else:
        print("No scores provided. Usage: python3", sys.argv[0],
              "<score1> <score2> ...")


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    main()
