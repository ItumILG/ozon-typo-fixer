
MAX_ERRORS = 2
LETTERS_PER_ERROR = 3
PUNCTUATION = ".,!?;:()\"'«»—-…"  


def edit_distance(a, b):
    a = a.lower()
    b = b.lower()
    width = len(a)
    height = len(b)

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
                dist[i - 1][j] + 1,
                dist[i][j - 1] + 1,
                dist[i - 1][j - 1] + replace_cost 
            )
    return dist[width][height]


def find_similar(word, words):
    best_distance = 100
    best_words = []

    for dict_word in words:
        distance = edit_distance(word, dict_word)
        if distance < best_distance:
            best_distance = distance
            best_words = [dict_word]
        elif distance == best_distance:
            best_words.append(dict_word)

    return best_distance, best_words


def correct_line(line, words):
    result = []

    for token in line.split():
        word = token.strip(PUNCTUATION)
        if word == "":
            result.append(token)
            continue

        distance, similar = find_similar(word, words)

        allowed_errors = min(MAX_ERRORS, len(word) // LETTERS_PER_ERROR)

        if distance == 0:
            result.append(token)
        elif distance > allowed_errors:
            print(f"  {word}: нет такого товара")
            result.append(token)
        else:
            print(f"  {word}: возможно вы имели ввиду {', '.join(similar)}")
            new_word = similar[0]
            if word[0].isupper():
                new_word = new_word[0].upper() + new_word[1:]
            result.append(token.replace(word, new_word))

    return " ".join(result)


def main():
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
