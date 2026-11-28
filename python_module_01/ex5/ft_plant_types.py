#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str = "", height:  float = 0.0,
                 age: int = 0, growth: float = 0.0) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.grwoth = growth

        def age_plus_one(self) -> None:
            self.age += 1

        def show_title(self) -> None:
            print("=== Garden Plant Types ===")

        def show_plant(self) -> None:
            print(f"=== {self.__class__.__name__}")

        def show_basics(self) -> None:
            print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


class Flower(Plant):
    def __init__(self, name, height, age, color: str = "",
                 blooming: bool = False) -> None:
        self.color = color
        self.blooming = blooming
        super().__init__(name, height, age)
        super().show_plant()
        super().show_basics()

    def bloom(self) -> None:
        self.blooming = True
        print(f"{self.name} is blooming beautifully!")

    def show_flower(self) -> None:
        print(f"Color: {self.color}")
        if self.blooming is False:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name, height, age, diameter: float = 0.0) -> None:
        self.diameter = diameter
        super().__init__(name, height, age)
        super().show_plant()
        super().show_basics()

    def produce_shade(self) -> None:
        print(
            f"{self.__class__.__name__} {self.name} now produces a shade of"
            f"{self.height:.1f} long and {self.diameter:.1f}m wide."
            )

    def show_tree(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(self, name, height, age, growth, season: str = "",
                 nutrition: int = 0) -> None:
        self.season = season
        self.nutrition = nutrition
        super().__init__(name, height, age, growth)
        super().show_plant()
        super().show_basics()

    def grow_tomato(self) -> None:
        self.height = round(self.height + self.growth, 1)

    def show_vegetable(self) -> None:
        print(f"Harvest season: {self.season}")
        print(f"Nutritional value: {self.nutrition}")


def main() -> None:
    rose = Flower("Rose", 15, 10, "red", False)
    oak = Tree("Oak", 200, 365, 5)
    tomato = Vegetable("Tomato", 5, 10, 2.1, "April", 0)

    Plant.show.title()

    rose.show_plant()
    rose.show_basics()
    rose.show_flower()
    rose.bloom()
    rose.show_flower()

    oak.show_plant()
    oak.show_basics()
    oak.show_tree()
    oak.produce_shade()
    oak.show_tree()

    tomato.show_plant()
    tomato.show_basiscs()
    tomato.show_vegetable()
    
