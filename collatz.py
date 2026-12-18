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


if __name__ == "__main__":
    print("Пример из задания:")
    print("n = 3")
    print("syracuse_sequence(3) =", syracuse_sequence(3))
    print("syracuse_max(3) =", syracuse_max(3))

    print("\nСвои примеры:")
    for n in (6, 7):
        print(f"\nn = {n}")
        print("syracuse_sequence =", syracuse_sequence(n))
        print("syracuse_max =", syracuse_max(n))