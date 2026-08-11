
def total_salary(path):
    try:

        total = 0

        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        count = len(lines)

        for line in lines:
            _, salary = line.strip().split(",")
            salary = int(salary)
            total += salary

        average = total / count

        return total, average
    except FileNotFoundError:
        print("Файл не знайдено")
        return 0, 0


total, average = total_salary("salary.txt")

print(f"Загальна сума зарплат {total}")
print(f"Середня зарплата {average}")

  
  