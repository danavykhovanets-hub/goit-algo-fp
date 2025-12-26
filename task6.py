def greedy_algorithm(items, budget):
    food_list = []
    for name, info in items.items():
        cost = info["cost"]
        calories = info["calories"]
        ratio = calories / cost
        food_list.append((name, cost, calories, ratio))

    food_list.sort(key=lambda x: x[3], reverse=True)

    chosen = []
    total_cost = 0
    total_calories = 0

    for name, cost, calories, _ in food_list:
        if total_cost + cost <= budget:
            chosen.append(name)
            total_cost += cost
            total_calories += calories

    return chosen, total_cost, total_calories


def dynamic_programming(items, budget):
    names = list(items.keys())
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = names[i - 1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for b in range(budget + 1):
            dp[i][b] = dp[i - 1][b]

            if cost <= b:
                dp[i][b] = max(dp[i][b], dp[i - 1][b - cost] + calories)

    
    chosen = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            name = names[i - 1]
            chosen.append(name)
            b -= items[name]["cost"]

    chosen.reverse()

    total_calories = dp[n][budget]
    total_cost = sum(items[name]["cost"] for name in chosen)

    return chosen, total_cost, total_calories


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    budget = int(input("Введіть бюджет: "))

    g_items, g_cost, g_cal = greedy_algorithm(items, budget)
    print("\nЖадібний алгоритм:")
    print("Обрані страви:", g_items)
    print("Вартість:", g_cost)
    print("Калорії:", g_cal)

    dp_items, dp_cost, dp_cal = dynamic_programming(items, budget)
    print("\nДинамічне програмування:")
    print("Обрані страви:", dp_items)
    print("Вартість:", dp_cost)
    print("Калорії:", dp_cal)