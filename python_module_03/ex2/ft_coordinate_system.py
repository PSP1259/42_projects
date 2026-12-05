import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z': ")

        try:
            s0, s1, s2 = raw.split(",")
        except ValueError:
            print("Invalid syntax")
            continue

        s0 = s0.strip()
        s1 = s1.strip()
        s2 = s2.strip()

        try:
            x = float(s0)
        except ValueError as err:
            print(f"Error on parameter '{s0}': {err}")
            continue

        try:
            y = float(s1)
        except ValueError as err:
            print(f"Error on parameter '{s1}': {err}")
            continue

        try:
            z = float(s2)
        except ValueError as err:
            print(f"Error on parameter '{s2}': {err}")
            continue

        return (x, y, z)


def distance(
    x1: float,
    y1: float,
    z1: float,
    x2: float,
    y2: float,
    z2: float,
) -> float:
    return round(
        math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2), 4)


def main() -> None:
    print("Get a first set of coordinates")
    first = get_player_pos()
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={first[0]}, Y={first[1]}, Z={first[2]}")

    dist_center = distance(0.0, 0.0, 0.0, first[0], first[1], first[2])
    print("Distance to center:", dist_center)

    print("\nGet a second set of coordinates")
    second = get_player_pos()

    dist_points = distance(
        first[0],
        first[1],
        first[2],
        second[0],
        second[1],
        second[2],
    )
    print("Distance between the 2 sets of coordinates:", dist_points)


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    main()
