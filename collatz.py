from typing import List


def syracuse_sequence(n: int) -> List[int]:
    """Возвращает сиракузскую последовательность для заданного N."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("N должно быть целым числом")
    if n <= 0:
        raise ValueError("N должно быть положительным числом")

    sequence = [n]
    current = n

    while current != 1:
        if current % 2 == 0:
            current = current // 2
        else:
            current = 3 * current + 1
        sequence.append(current)

    return sequence


def syracuse_max(n: int) -> int:
    """Находит максимум в сиракузской последовательности без max()."""
    sequence = syracuse_sequence(n)

    maximum = sequence[0]
    for value in sequence[1:]:
        if value > maximum:
            maximum = value

    return maximum


def read_positive_int(prompt: str) -> int:
    """Читает положительное целое число с клавиатуры."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть положительным.")
            continue
        return value


def print_menu() -> None:
    """Выводит меню программы."""
    print("\nМеню:")
    print("1 - Пример из задания (N = 3)")
    print("2 - Ввести своё N")
    print("0 - Выход")


def main() -> None:
    """Запускает интерактивный режим программы."""
    while True:
        print_menu()
        choice = input("Выберите пункт меню: ").strip()
        if choice == "0":
            print("Программа завершена.")
            break
        if choice == "1":
            n = 3
        elif choice == "2":
            n = read_positive_int("Введите N: ")
        else:
            print("Ошибка: выберите 0, 1 или 2.")
            continue
        try:
            seq = syracuse_sequence(n)
            maximum = syracuse_max(n)
        except (ValueError, TypeError) as error:
            print(f"Ошибка: {error}")
            continue
        print(f"syracuse_sequence({n}) = {seq}")
        print(f"syracuse_max({n}) = {maximum}")


if __name__ == "__main__":
    main()