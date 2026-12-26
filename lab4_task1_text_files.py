from pathlib import Path

FILE = Path(__file__).with_name("notes_variant9.txt")


def create_file(path, lines):
    try:
        with open(path, "w", encoding="utf-8") as file:
            for line in lines:
                file.write(line.strip() + "\n")
        return True
    except OSError as error:
        print(f"Помилка створення файлу: {error}")
        return False


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.readlines()
    except (OSError, UnicodeError) as error:
        print(f"Помилка відкриття або читання файлу: {error}")
        return None


def analyze(lines):
    nonempty = [line.strip() for line in lines if line.strip()]
    words = sum(len(line.split()) for line in nonempty)
    longest = max(nonempty, key=len, default="")
    return len(nonempty), words, longest


def main():
    while True:
        print("\n1 — Створити файл; 2 — Переглянути й проаналізувати; 3 — Перевірити помилку відкриття; 0 — Вихід")
        choice = input("Вибір: ").strip()
        if choice == "0":
            print("Роботу завершено.")
            break
        if choice == "1":
            try:
                count = int(input("Кількість рядків: "))
                if count < 1:
                    raise ValueError
            except ValueError:
                print("Помилка: введіть додатне ціле число.")
                continue
            lines = [input(f"Рядок {i + 1}: ") for i in range(count)]
            if create_file(FILE, lines):
                print("Файл створено:", FILE.name)
        elif choice in ("2", "3"):
            target = FILE if choice == "2" else FILE.with_name("missing_variant9.txt")
            lines = read_file(target)
            if lines is not None:
                print("Вміст файлу:")
                for line in lines:
                    print(line.rstrip("\n"))
                count, words, longest = analyze(lines)
                print("Непорожніх рядків:", count)
                print("Слів:", words)
                print("Найдовший рядок:", longest)
        else:
            print("Невідомий пункт меню.")


if __name__ == "__main__":
    main()
