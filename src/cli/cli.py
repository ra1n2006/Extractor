from coordinate_extractor.regex_matcher import extract_coordinates

"""Читает пользовательский ввод и выводит оттуда координаты"""
def read_input() -> None:
    print("Выберите источник данных:")
    print("1 — Пользовательский ввод")
    print("2 — Чтение из файла")

    choice = input("Введите число\n")

    if choice == "1":
        text = input("Введите текст\n")

    elif choice == "2":
        path = input("Введите путь к файлу").strip('"')

        try:
            with open(path, "r", encoding="utf-8") as file:
                text = file.read()
        except FileNotFoundError:
            print("Файл не найден")
            return

    else:
        print("Неверный выбор")
        return

    coordinates = extract_coordinates(text)

    if not coordinates:
        print("Координаты во входных данных не найдены")
        return
    for i in extract_coordinates(text):
        print(f'{i[0]}:')
        print(i[1])
        print()
