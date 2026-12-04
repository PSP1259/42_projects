import sys


def main() -> None:
    inventory: dict[str, int] = {}

    for argv in sys.argv[1:]:
        parts: list[str] = argv.split(":")
        if len(parts) != 2 or not parts[0] or not parts[1]:
            print(f"Error - invalid parameter '{argv}'")
            continue

        item: str = parts[0]
        raw_qty: str = parts[1]

        if item in inventory.keys():
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            qty: int = int(raw_qty)
            inventory.update({item: qty})
        except ValueError as err:
            print(f"Quantity error for '{item}': {err}")

    print()

    print(f"Got inventory: {inventory}")

    item_list: list[str] = list(inventory.keys())
    print(f"Item list: {item_list}")

    if len(item_list) == 0:
        return

    total_qty: int = sum(inventory.values())
    print(f"Total quantity of the {len(item_list)} items: {total_qty}")

    most_item: str = item_list[0]
    least_item: str = item_list[0]

    for item in item_list:
        qty = inventory[item]
        if total_qty > 0:
            pct: float = round((qty / total_qty) * 100, 1)
        else:
            pct = 0.0

        print(f"Item {item} represents {pct}%")

        if qty > inventory[most_item]:
            most_item = item
        if qty < inventory[least_item]:
            least_item = item

    # 5. Most & Least abundant dynamisch ausgeben
    print(f"Item most abundant: {most_item} "
          f"with quantity {inventory[most_item]}")
    print(f"Item least abundant: {least_item} "
          f"with quantity {inventory[least_item]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===\n")
    main()
