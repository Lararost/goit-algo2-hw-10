import random
import timeit

import matplotlib.pyplot as plt


def randomized_quick_sort(arr):
    """
    Сортування QuickSort із випадковим вибором опорного елемента.
    """
    if len(arr) <= 1:
        return arr

    pivot = random.choice(arr)

    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]

    return (
        randomized_quick_sort(less)
        + equal
        + randomized_quick_sort(greater)
    )


def deterministic_quick_sort(arr):
    """
    Сортування QuickSort із детермінованим вибором pivot.
    Як pivot використовується середній елемент масиву.
    """
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]

    return (
        deterministic_quick_sort(less)
        + equal
        + deterministic_quick_sort(greater)
    )


def measure_sorting_time(sort_function, array, repeats=5):
    """
    Вимірює середній час сортування масиву.
    Кожен запуск отримує нову копію початкового масиву.
    """
    execution_times = timeit.repeat(
        stmt=lambda: sort_function(array.copy()),
        repeat=repeats,
        number=1,
    )

    return sum(execution_times) / repeats


def print_results(sizes, randomized_times, deterministic_times):
    """
    Виводить результати порівняння у Terminal.
    """
    print("\nРезультати порівняння:\n")

    print(
        f"{'Розмір масиву':<18}"
        f"{'Randomized QuickSort':<28}"
        f"{'Deterministic QuickSort':<28}"
    )

    print("-" * 74)

    for size, random_time, deterministic_time in zip(
        sizes,
        randomized_times,
        deterministic_times,
    ):
        print(
            f"{size:<18}"
            f"{random_time:<28.4f}"
            f"{deterministic_time:<28.4f}"
        )


def create_chart(sizes, randomized_times, deterministic_times):
    """
    Будує графік порівняння часу роботи алгоритмів.
    """
    plt.figure(figsize=(10, 6))

    plt.plot(
        sizes,
        randomized_times,
        marker="o",
        label="Рандомізований QuickSort",
    )

    plt.plot(
        sizes,
        deterministic_times,
        marker="o",
        label="Детермінований QuickSort",
    )

    plt.xlabel("Розмір масиву")
    plt.ylabel("Середній час виконання (секунди)")
    plt.title(
        "Порівняння рандомізованого "
        "та детермінованого QuickSort"
    )

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        "quicksort_comparison.png",
        dpi=150,
    )

    plt.show()


def main():
    random.seed(42)

    sizes = [
        10_000,
        50_000,
        100_000,
        500_000,
    ]

    randomized_times = []
    deterministic_times = []

    for size in sizes:
        test_array = [
            random.randint(0, 1_000_000)
            for _ in range(size)
        ]

        randomized_time = measure_sorting_time(
            randomized_quick_sort,
            test_array,
        )

        deterministic_time = measure_sorting_time(
            deterministic_quick_sort,
            test_array,
        )

        randomized_times.append(randomized_time)
        deterministic_times.append(deterministic_time)

        print(f"Розмір масиву: {size}")
        print(
            f"   Рандомізований QuickSort: "
            f"{randomized_time:.4f} секунд"
        )
        print(
            f"   Детермінований QuickSort: "
            f"{deterministic_time:.4f} секунд"
        )
        print()

    print_results(
        sizes,
        randomized_times,
        deterministic_times,
    )

    create_chart(
        sizes,
        randomized_times,
        deterministic_times,
    )

    print("\nВисновок:")
    print(
        "Обидва алгоритми в середньому мають "
        "складність O(n log n)."
    )
    print(
        "Рандомізований QuickSort зменшує ризик "
        "систематично невдалого вибору опорного елемента."
    )
    print(
        "Для випадкових масивів результати обох підходів "
        "зазвичай близькі, однак конкретний час залежить "
        "від вибору pivot та структури вхідних даних."
    )


if __name__ == "__main__":
    main()
