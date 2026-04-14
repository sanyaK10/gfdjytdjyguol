grades = []
for i in range(8):
    grade = float(input(f"Введіть оцінку №{i+1}: "))
    grades.append(grade)
average = sum(grades) / len(grades)
count_above_7 = 0
for grade in grades:
    if grade > 7:
        count_above_7 += 1
print(f"Середня оцінка: {average}")
print(f"Кількість оцінок вище 7: {count_above_7}")
