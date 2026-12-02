# Исправление опечаток в тексте с помощью редакционного расстояния (Левенштейна).
# Регистр не в почете.
# Запуск: python levenshtein.py

MAX_ERRORS = 2                      # больше двух ошибок - считаем, что такого товара нет
LETTERS_PER_ERROR = 3               # одна допустимая ошибка на каждые 3 буквы слова
PUNCTUATION = ".,!?;:()\"'«»—-…"    # знаки, которые отделяются от слова по краям


def edit_distance(a, b):
    """
    Считает редакционное расстояние (Левенштейна) без учёта регистра.

    Параметры:
        a (str): первое слово
        b (str): второе слово

    Возвращаемое значение:
        int: минимальное число вставок, удалений и замен символов,
             чтобы превратить слово a в слово b

    Пример вызова:
        edit_distance("малоко", "Молоко") -> 1
    """
    a = a.lower()
    b = b.lower()
    width = len(a)
    height = len(b)

    # dist[i][j] - расстояние между первыми i буквами a и первыми j буквами b
    dist = [[0] * (height + 1) for i in range(width + 1)]

    for i in range(width + 1):
        dist[i][0] = i
    for j in range(height + 1):
        dist[0][j] = j

    for i in range(1, width + 1):
        for j in range(1, height + 1):
            replace_cost = 1
            if a[i - 1] == b[j - 1]:
                replace_cost = 0
            dist[i][j] = min(
                dist[i - 1][j] + 1,                # удаление
                dist[i][j - 1] + 1,                # вставка
                dist[i - 1][j - 1] + replace_cost  # замена
            )
    return dist[width][height]


def find_similar(word, words):
    """
    Ищет в словаре самые похожие слова.

    Параметры:
        word (str): слово, которое нужно проверить
        words (list[str]): словарь

    Возвращаемое значение:
        tuple[int, list[str]]: наименьшее расстояние и список слов с этим расстоянием

    Пример вызова:
        find_similar("малоко", ["молоко", "сыр"]) -> (1, ["молоко"])
    """
    best_distance = 100
    best_words = []

    for dict_word in words:
        distance = edit_distance(word, dict_word)
        if distance < best_distance:
            best_distance = distance
            best_words = [dict_word]          # нашли слово ближе - начинаем заново
        elif distance == best_distance:
            best_words.append(dict_word)      # такое же расстояние - добавляем

    return best_distance, best_words


def correct_line(line, words):
    """
    Исправляет все слова в строке и печатает подсказки по каждому.

    Параметры:
        line (str): строка текста
        words (list[str]): словарь

    Возвращаемое значение:
        str: строка, в которой слова с ошибками заменены на самые похожие

    Пример вызова:
        correct_line("купил малоко", ["купил", "молоко"]) -> "купил молоко"
    """
    result = []

    for token in line.split():
        word = token.strip(PUNCTUATION)        # слово без знаков по краям
        if word == "":
            result.append(token)               # одни знаки препинания - оставляем как есть
            continue

        distance, similar = find_similar(word, words)

        # Сколько ошибок допускаем: в коротком слове меньше, но не больше MAX_ERRORS.
        # Слова из 1-2 букв ("и", "на") не исправляются совсем.
        allowed_errors = min(MAX_ERRORS, len(word) // LETTERS_PER_ERROR)

        if distance == 0:
            result.append(token)               # слово написано правильно
        elif distance > allowed_errors:
            print(f"  {word}: нет такого товара")
            result.append(token)               # не знаем, как исправить - оставляем
        else:
            print(f"  {word}: возможно вы имели ввиду {', '.join(similar)}")
            new_word = similar[0]
            if word[0].isupper():              # сохраняем заглавную букву (например, в начале предложения)
                new_word = new_word[0].upper() + new_word[1:]
            result.append(token.replace(word, new_word))

    return " ".join(result)


def main():
    """
    Главная функция: загружает словарь и исправляет введённые строки.

    Параметры:
        ничего (словарь читается из файла words.txt, текст - с клавиатуры)

    Возвращаемое значение:
        ничего
    """
    try:
        with open("words.txt", encoding="utf-8") as file:
            words = [line.strip() for line in file if line.strip() != ""]
    except FileNotFoundError:
        print("Не удалось открыть файл words.txt")
        return

    print("Загружено слов:", len(words))

    while True:
        line = input("Введите текст (пустая строка - выход): ")
        if line.strip() == "":
            break
        print("Исправлено:", correct_line(line, words))


main()

# Мои наблюдения
#   сверять длину слова, должно быть отличие на +-1, в редких случаях отдельно прописывать
#   Больше 4 ошибок - странно
#   Надо бы придумать метод, как переводить слова, напечатанные на другой раскладке
