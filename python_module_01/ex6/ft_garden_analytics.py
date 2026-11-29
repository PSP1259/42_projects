#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.growth = growth
        self._stats: Plant.Stats = self.Stats()

    def add_age(self, days: int = 1) -> None:
        self._stats.record_age()
        self.age += days

    def age_plus_one(self) -> None:
        self.add_age(1)

    def show_plant(self) -> None:
        print(f"=== {self.__class__.__name__}")

    def show_basics(self) -> None:
        self._stats.record_show()
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    @staticmethod
    def is_older_than_one_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls, name: str = "Unknown plant") -> "Plant":
        return cls(name, 0.0, 0)

    class Stats:
        def __init__(self) -> None:
            self._grow_count: int = 0
            self._age_count: int = 0
            self._show_count: int = 0
            self._shade_count: int = 0

        def record_grow(self) -> None:
            self._grow_count += 1

        def record_age(self) -> None:
            self._age_count += 1

        def record_show(self) -> None:
            self._show_count += 1

        def record_shade(self) -> None:
            self._shade_count += 1

        def show_stats(self, include_shade: bool = False) -> None:
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, {self._show_count} show"
            )
            if include_shade:
                print(f"{self._shade_count} shade")


class Flower(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0, color: str = "",
                 blooming: bool = False) -> None:
        super().__init__(name, height, age, growth)
        self.color = color
        self.blooming = blooming

    def bloom(self) -> None:
        self.blooming = True

    def grow_rose(self) -> None:
        self._stats.record_grow()
        self.height = round(self.height + self.growth, 1)

    def show_flower(self) -> None:
        super().show_basics()
        print(f"Color: {self.color}")
        if self.blooming is False:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, diameter: float = 0.0,
                 shadow: int = 0) -> None:
        super().__init__(name, height, age)
        self.diameter = diameter
        self.shadow = shadow

    def produce_shade(self) -> None:
        self._stats.record_shade()
        print(
            f"{self.__class__.__name__} {self.name} now produces a shade of "
            f"{self.height:.1f}cm long and {self.diameter:.1f}cm wide."
            )

    def show_shadow(self) -> None:
        print(f"{self.shadow} shade")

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


class Seed(Flower):
    def __init__(self, name: str = "", height: float = 0.0,
                 age: int = 0, growth: float = 0.0, color: str = "",
                 blooming: bool = False, seeds: int = 42) -> None:
        super().__init__(name, height, age, growth, color, blooming)
        self._seeds = seeds

    def grow_sunflower(self) -> None:
        self._stats.record_grow()
        self.height = round(self.height + self.growth, 1)

    def bloom_seed(self) -> None:
        super().bloom()

    def get_seeds(self) -> int:
        if not self.blooming:
            return 0
        return self._seeds

    def show_seed(self) -> None:
        super().show_flower()
        print(f"Seeds: {self.get_seeds()}")


def display_plant_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant._stats.show_stats(include_shade=isinstance(plant, Tree))


def main() -> None:
    rose = Flower("Rose", 15, 10, 8, "red", False)
    oak = Tree("Oak", 200, 365, 5)
    sunflower = Seed("Sunflower", 80, 45, 30.0, "yellow", False, 42)
    anonym = Plant.create_anonymous()

    print("=== Garden statistics ===")
    print("=== Check year-old ===")
    print(
        f"Is 30 days more than a year? "
        f"-> {Plant.is_older_than_one_year(30)}"
        )
    print(
        f"Is 400 days more than a year? -> {Plant.is_older_than_one_year(400)}"
        )

    rose.show_plant()
    rose.show_flower()
    display_plant_statistics(rose)
    rose.bloom()
    rose.grow_rose()
    rose.show_flower()
    display_plant_statistics(rose)

    oak.show_plant()
    oak.show_tree()
    display_plant_statistics(oak)
    oak.produce_shade()
    display_plant_statistics(oak)

    sunflower.show_plant()
    sunflower.show_seed()
    sunflower.add_age(20)
    sunflower.grow_sunflower()
    sunflower.bloom_seed()
    sunflower.show_seed()
    display_plant_statistics(sunflower)

    print("=== Anonymous ===")
    anonym.show_basics()
    display_plant_statistics(anonym)


if __name__ == "__main__":
    main()
