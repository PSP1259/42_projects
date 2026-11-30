class GardenError(Exception):
    def __init__(self, messages: str) -> None:
        super().__init__(messages)


class WaterError(GardenError):
    def __init__(self, messages: str) -> None:
        super().__init__(messages)


class PlantError(GardenError):
    def __init__(self, messages: str) -> None:
        super().__init__(messages)


def test_cases() -> None:

    print("Testing PlantError...")

    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as err:
        print(f"Caught PlantError: {err}\n")

    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as err:
        print(f"Caught WaterError: {err}\n")

    print("Testing catching all garden errors...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except GardenError as err:
        print(f"Caught a garden error: {err}")

    try:
        raise WaterError("Not enough water in the tank!")
    except GardenError as err:
        print(f"Caught a garden error: {err}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")
    test_cases()
    print()
    print("All custom error types work correctly!")
