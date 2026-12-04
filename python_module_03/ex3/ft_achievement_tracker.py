import random


def achievements_list() -> list[str]:
    achievements: list[str] = [
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'First Steps', 'Collector Supreme', 'Untouchable',
        'Sharp Mind', 'Boss Slayer', 'Hidden Path Finder'
    ]
    return achievements


def gen_player_achievements() -> set[str]:
    p: set[str] = set()
    all_items = achievements_list()
    count = random.randint(6, len(all_items))

    for _ in range(count):
        p.add(random.choice(all_items))

    return p


def main() -> None:
    a = gen_player_achievements()
    b = gen_player_achievements()
    c = gen_player_achievements()
    d = gen_player_achievements()

    print("Player Alice:", a)
    print("Player Bob:", b)
    print("Player Charlie:", c)
    print("Player Dylan:", d)
    print()

    all_distinct = a.union(b, c, d)
    common = a.intersection(b, c, d)
    total_achievements = set(achievements_list())

    print("All distinct achievements:", all_distinct)
    print("Common achievements:", common)
    print()

    only_alice_others = b.union(c, d)
    only_bob_others = a.union(c, d)
    only_charlie_others = a.union(b, d)
    only_dylan_others = a.union(b, c)

    print("Only Alice has:", a.difference(only_alice_others))
    print("Only Bob has:", b.difference(only_bob_others))
    print("Only Charlie has:", c.difference(only_charlie_others))
    print("Only Dylan has:", d.difference(only_dylan_others))
    print()

    print("Alice is missing:", total_achievements.difference(a))
    print("Bob is missing:", total_achievements.difference(b))
    print("Charlie is missing:", total_achievements.difference(c))
    print("Dylan is missing:", total_achievements.difference(d))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    main()
