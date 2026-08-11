def get_cats_info(path):
    try:
        cats = []

        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        for line in lines:
            cat_id, name, age = line.strip().split(",")

            cat = {
                "id": cat_id,
                "name": name,
                "age": age
            }

            cats.append(cat)

        return cats

    except FileNotFoundError:
        print("Файл не знайдено.")
        return []

cats_info = get_cats_info("cats.txt")
print(cats_info)      