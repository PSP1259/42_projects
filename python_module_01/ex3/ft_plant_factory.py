#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0) -> None:
        self.name = name
        self.height = height
        self.days_old = age
        self.growth = growth

    def grow(self) -> None:
        self.height = round(self.height + self.growth, 1)

    def age(self) -> None:
        self.days_old += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.days_old} days old")


def main() -> None:
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 80.0, 45)
    fern = Plant("Fern", 15.0, 120)

    print("=== Plant Factory Output ===")
    for plant in [rose, oak, cactus, sunflower, fern]:
        print("Created: ", end="")
        plant.show()


if __name__ == "__main__":
    main()
