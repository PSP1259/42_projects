#!/usr/bin/env python3


class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_count: int = 0
            self._age_count: int = 0
            self._show_count: int = 0

        def record_grow(self) -> None:
            self._grow_count += 1

        def record_age(self) -> None:
            self._age_count += 1

        def record_show(self) -> None:
            self._show_count += 1

        def show_stats(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, {self._show_count} show"
            )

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
        self._stats: Plant.Stats = self.Stats()

    def grow(self) -> None:
        self._stats.record_grow()
        self._height = round(self._height + self.growth, 1)

    def age(self, days: int = 1) -> None:
        self._stats.record_age()
        self._age += days

    def show_plant(self) -> None:
        print(f"=== {self.__class__.__name__}")

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def show_stats(self) -> None:
        self._stats.show_stats()

    @staticmethod
    def is_older_than_one_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls, name: str = "Unknown plant") -> "Plant":
        return cls(name, 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0, color: str = "",
                 blooming: bool = False) -> None:
        super().__init__(name, height, age, growth)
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
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_count: int = 0

        def record_shade(self) -> None:
            self._shade_count += 1

        def show_stats(self) -> None:
            super().show_stats()
            print(f"{self._shade_count} shade")

    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, trunk_diameter: float = 0.0) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._tree_stats: Tree.Stats = self.Stats()
        self._stats = self._tree_stats

    def produce_shade(self) -> None:
        self._tree_stats.record_shade()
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


class Seed(Flower):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0, color: str = "",
                 blooming: bool = False, seeds: int = 42) -> None:
        super().__init__(name, height, age, growth, color, blooming)
        self._seeds = seeds

    def get_seeds(self) -> int:
        if not self.blooming:
            return 0
        return self._seeds

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.get_seeds()}")


def display_plant_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_stats()


def main() -> None:
    rose = Flower("Rose", 15, 10, 8, "red", False)
    oak = Tree("Oak", 200, 365, 5)
    sunflower = Seed("Sunflower", 80, 45, 30.0, "yellow", False, 42)
    anonym = Plant.create_anonymous()

    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(
        f"Is 30 days more than a year? "
        f"-> {Plant.is_older_than_one_year(30)}"
    )
    print(
        f"Is 400 days more than a year? "
        f"-> {Plant.is_older_than_one_year(400)}"
    )

    rose.show_plant()
    rose.show()
    display_plant_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_plant_statistics(rose)

    oak.show_plant()
    oak.show()
    display_plant_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_plant_statistics(oak)

    sunflower.show_plant()
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_plant_statistics(sunflower)

    print("=== Anonymous")
    anonym.show()
    display_plant_statistics(anonym)


if __name__ == "__main__":
    main()
