import random


def ft_players_org() -> list[str]:
    players = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma',
               'Gregory', 'john', 'kevin', 'Liam']
    return players


def main() -> None:
    players = ft_players_org()
    print(f"Initial list of players: {players}")

    players_upper: list[str] = [p.capitalize() for p in players]
    print(f"New list with all names capitalized: {players_upper}")

    players_real: list[str] = [p for p in players if p.istitle()]
    print(f"New list of capitalized names only: {players_real}")

    scores: dict[str, int] = {
        p: random.randint(50, 800) for p in players_upper
        }
    print(f"Score dict: {scores}")

    score_average: float = round(sum(scores.values()) / len(scores), 2)
    print(f"Score average is {score_average}")

    high_scores: dict[str, int] = {
        k: v for k, v in scores.items() if v > score_average
        }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    main()
