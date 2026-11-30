def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")

    for test_input in ("25", "abc"):
        print(f"Input data is '{test_input}'")
        try:
            temp = input_temperature(test_input)
            print(f"Temperature is now {temp}°C\n")
        except ValueError as err:
            print(f"Caught input_temperature error: {err}\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
