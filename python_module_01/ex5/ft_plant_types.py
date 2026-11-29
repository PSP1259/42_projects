#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0) -> None:
        self.name = name
        self._height: float = 0.0
        self._age: int = 0
        self.growth = growth
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
        else:
            self._height = height
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
        else:
            self._age = age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height >= 0:
            self._height = height
        else:
            print(f"{self.name}: Error, height can't be negative")

    def set_age(self, age: int) -> None:
        if age >= 0:
            self._age = age
        else:
            print(f"{self.name}: Error, age can't be negative")

    def grow(self) -> None:
        self._height = round(self._height + self.growth, 1)

    def age(self, days: int = 1) -> None:
        self._age += days

    def show_plant(self) -> None:
        print(f"=== {self.__class__.__name__}")

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")


class Flower(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, color: str = "",
                 blooming: bool = False) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming = blooming

    def bloom(self) -> None:
        self.blooming = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if not self.blooming:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, trunk_diameter: float = 0.0) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"{self.__class__.__name__} {self.name} now produces a shade of "
            f"{self._height:.1f}cm long and {self.trunk_diameter:.1f}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0,
                 harvest_season: str = "",
                 nutritional_value: int = 0) -> None:
        super().__init__(name, height, age, growth)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


def main() -> None:
    rose = Flower("Rose", 15, 10, "red", False)
    oak = Tree("Oak", 200, 365, 5)
    tomato = Vegetable("Tomato", 5, 10, 2.1, "April", 0)

    print("=== Garden Plant Types ===")

    rose.show_plant()
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    oak.show_plant()
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    tomato.show_plant()
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.age()
        tomato.grow()
    tomato.show()


if __name__ == "__main__":
    main()
