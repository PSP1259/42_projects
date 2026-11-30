def input_temperature(temp_str: str) -> int:
    num = int(temp_str)
    if num < 0:
        raise ValueError(f"{num}°C is too cold for plants (min 0°C)")
    if num > 40:
        raise ValueError(f"{num}°C is too hot for plants (max 40°C)")
    return num


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")

    for test_input in ("25", "abc", "100", "-50"):
        print(f"Input data is '{test_input}'")
        try:
            temp = input_temperature(test_input)
            print(f"Temperature is now {temp}°C\n")
        except ValueError as err:
            print(f"Caught input_temperature error: {err}\n")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
