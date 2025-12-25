import pulp


model = pulp.LpProblem("Drink_Production_Optimization", pulp.LpMaximize)

Lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Continuous")
FruitJuice = pulp.LpVariable("FruitJuice", lowBound=0, cat="Continuous")

model += Lemonade + FruitJuice, "Total_Produced"

model += 2 * Lemonade + 1 * FruitJuice <= 100, "Water_Limit"
model += 1 * Lemonade <= 50, "Sugar_Limit"
model += 1 * Lemonade <= 30, "LemonJuice_Limit"
model += 2 * FruitJuice <= 40, "FruitPuree_Limit"

# Розв'язання без логу
model.solve(pulp.PULP_CBC_CMD(msg=False))

status = pulp.LpStatus[model.status]
total = pulp.value(model.objective)

print("Статус розв’язку:", status)

if status == "Optimal":
    print(f"Оптимально виробляти Lemonade: {Lemonade.varValue}")
    print(f"Оптимально виробляти FruitJuice: {FruitJuice.varValue}")
    print(f"Максимальна загальна кількість продуктів: {total}")

    # Перевірка використання ресурсів (для контролю)
    water_used = 2 * Lemonade.varValue + 1 * FruitJuice.varValue
    sugar_used = 1 * Lemonade.varValue
    lemonjuice_used = 1 * Lemonade.varValue
    fruitpuree_used = 2 * FruitJuice.varValue

    print("\nПеревірка використання ресурсів:")
    print(f"Water використано: {water_used} / 100")
    print(f"Sugar використано: {sugar_used} / 50")
    print(f"LemonJuice використано: {lemonjuice_used} / 30")
    print(f"FruitPuree використано: {fruitpuree_used} / 40")
else:
    print("Оптимальне рішення не знайдено. Перевірте обмеження або модель.")
