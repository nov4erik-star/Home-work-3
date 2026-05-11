def read_cook_book(file_path):
    cook_book = {}

    with open(file_path, encoding='utf-8') as file:
        while True:
            dish_name = file.readline().strip()

            if not dish_name:
                break

            ingredients_count = int(file.readline().strip())
            ingredients = []

            for _ in range(ingredients_count):
                ingredient_line = file.readline().strip()
                ingredient_name, quantity, measure = ingredient_line.split(' | ')

                ingredients.append(
                    {
                        'ingredient_name': ingredient_name,
                        'quantity': int(quantity),
                        'measure': measure
                    }
                )

            cook_book[dish_name] = ingredients
            file.readline()

    return cook_book


def get_shop_list_by_dishes(cook_book, dishes, person_count):
    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            continue

        for ingredient in cook_book[dish]:
            ingredient_name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity = ingredient['quantity'] * person_count

            if ingredient_name in shop_list:
                shop_list[ingredient_name]['quantity'] += quantity
            else:
                shop_list[ingredient_name] = {
                    'measure': measure,
                    'quantity': quantity
                }

    return shop_list


def read_file_info(file_name):
    with open(file_name, encoding='utf-8') as file:
        lines = file.readlines()

    return {
        'file_name': file_name,
        'lines_count': len(lines),
        'lines': lines
    }


def merge_files(file_names, result_file_name):
    files_info = []

    for file_name in file_names:
        file_info = read_file_info(file_name)
        files_info.append(file_info)

    files_info.sort(key=lambda file_info: file_info['lines_count'])

    with open(result_file_name, 'w', encoding='utf-8') as result_file:
        for file_info in files_info:
            result_file.write(f"{file_info['file_name']}\n")
            result_file.write(f"{file_info['lines_count']}\n")
            result_file.writelines(file_info['lines'])

            if not file_info['lines'][-1].endswith('\n'):
                result_file.write('\n')


cook_book = read_cook_book('recipes.txt')

shop_list = get_shop_list_by_dishes(
    cook_book,
    ['Запеченный картофель', 'Омлет'],
    2
)

print(shop_list)
merge_files(['1.txt', '2.txt', '3.txt'], 'result.txt')