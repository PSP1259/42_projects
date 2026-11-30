def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 10 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        _ = "abc" + 1


def test_error_types() -> None:

    for op in (0, 1, 2, 3, 4):
        print(f"Testing operation {op}...")
        try:
            garden_operations(op)
            print("Operation completed successfully\n")
        except ValueError as err:
            print(f"Caught ValueError: {err}")
        except ZeroDivisionError as err:
            print(f"Caught ZeroDivisionError: {err}")
        except FileNotFoundError as err:
            print(f"Caught FileNotFoundError: {err}")
        except TypeError as err:
            print(f"Caught TypeError: {err}")

    for op in (0, 1, 2, 3, 4):
        try:
            garden_operations(op)
        except (ValueError, ZeroDivisionError,
                FileNotFoundError, TypeError) as err:
            print(f"Caught multiple errors in one block: {err}")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print()
    print("All error types tested successfully!")
