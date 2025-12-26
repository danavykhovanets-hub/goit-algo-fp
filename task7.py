import random
import matplotlib.pyplot as plt

N = 100000

counts = {}
for s in range(2, 13):
    counts[s] = 0

# Монте-Карло симуляція
for i in range(N):
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    s = d1 + d2
    counts[s] += 1

# Ймовірності за Монте-Карло
mc_probs = {}
for s in counts:
    mc_probs[s] = counts[s] / N

# Аналітичні (теоретичні) ймовірності
theory_probs = {
    2: 1/36,  3: 2/36,  4: 3/36,  5: 4/36,  6: 5/36,
    7: 6/36,
    8: 5/36,  9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36
}

# Вивід таблиці
print("Сума | Monte-Carlo | Теорія")
print("----------------------------")
for s in range(2, 13):
    print(s, " | ", round(mc_probs[s], 4), " | ", round(theory_probs[s], 4))


sums = []
mc_values = []
theory_values = []

for s in range(2, 13):
    sums.append(s)
    mc_values.append(mc_probs[s])
    theory_values.append(theory_probs[s])

plt.plot(sums, mc_values, label="Monte-Carlo")
plt.plot(sums, theory_values, label="Теорія")
plt.xlabel("Сума")
plt.ylabel("Ймовірність")
plt.title("Ймовірності сум при киданні двох кубиків")
plt.legend()
plt.show()
