#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.growth = growth

    def age_plus_one(self) -> None:
        self.age += 1

    def show_plant(self) -> None:
        print(f"=== {self.__class__.__name__}")

    def show_basics(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


class Flower(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, color: str = "",
                 blooming: bool = False) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming = blooming

    def bloom(self) -> None:
        self.blooming = True

    def show_flower(self) -> None:
        super().show_basics()
        print(f"Color: {self.color}")
        if self.blooming is False:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, diameter: float = 0.0) -> None:
        super().__init__(name, height, age)
        self.diameter = diameter

    def produce_shade(self) -> None:
        print(
            f"{self.__class__.__name__} {self.name} now produces a shade of "
            f"{self.height:.1f}cm long and {self.diameter:.1f}cm wide."
            )

    def show_tree(self) -> None:
        super().show_basics()
        print(f"Trunk diameter: {self.diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0,
                 season: str = "", nutrition: int = 0) -> None:
        super().__init__(name, height, age, growth)
        self.season = season
        self.nutrition = nutrition

    def grow_tomato(self) -> None:
        self.height = round(self.height + self.growth, 1)
        self.nutrition += 1

    def show_vegetable(self) -> None:
        super().show_basics()
        print(f"Harvest season: {self.season}")
        print(f"Nutritional value: {self.nutrition}")


def main() -> None:
    rose = Flower("Rose", 15, 10, "red", False)
    oak = Tree("Oak", 200, 365, 5)
    tomato = Vegetable("Tomato", 5, 10, 2.1, "April", 0)

    print("=== Garden Plant Types ===")

    rose.show_plant()
    rose.show_flower()
    rose.bloom()
    rose.show_flower()

    oak.show_plant()
    oak.show_tree()
    oak.produce_shade()

    tomato.show_plant()
    tomato.show_vegetable()
    for _ in range(1, 21):
        tomato.age_plus_one()
        tomato.grow_tomato()
    tomato.show_vegetable()


if __name__ == "__main__":
    main()
