class Teacher:
    def __init__(
        self,
        first_name,
        last_name,
        age,
        email,
        can_teach_subjects,
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()

    def __repr__(self):
        return (
            f"{self.first_name} {self.last_name}, "
            f"{self.age} років"
        )


def create_schedule(subjects, teachers):
    """
    Створює розклад занять за допомогою
    жадібного алгоритму покриття множини.

    На кожному кроці вибирається викладач,
    який може покрити найбільшу кількість
    ще не призначених предметів.

    Якщо таких викладачів декілька,
    обирається наймолодший.
    """

    uncovered_subjects = set(subjects)
    schedule = []

    # Очищуємо попередні призначення
    for teacher in teachers:
        teacher.assigned_subjects = set()

    while uncovered_subjects:
        best_teacher = None
        best_covered_subjects = set()

        for teacher in teachers:
            covered_subjects = (
                teacher.can_teach_subjects
                & uncovered_subjects
            )

            if len(covered_subjects) > len(best_covered_subjects):
                best_teacher = teacher
                best_covered_subjects = covered_subjects

            elif (
                len(covered_subjects) == len(best_covered_subjects)
                and covered_subjects
                and best_teacher is not None
                and teacher.age < best_teacher.age
            ):
                best_teacher = teacher
                best_covered_subjects = covered_subjects

        # Якщо жоден викладач не може покрити
        # предмети, що залишилися
        if best_teacher is None or not best_covered_subjects:
            return None

        best_teacher.assigned_subjects = best_covered_subjects

        schedule.append(best_teacher)

        uncovered_subjects -= best_covered_subjects

    return schedule


if __name__ == "__main__":
    # Множина предметів
    subjects = {
        "Математика",
        "Фізика",
        "Хімія",
        "Інформатика",
        "Біологія",
    }

    # Створення списку викладачів
    teachers = [
        Teacher(
            "Олександр",
            "Іваненко",
            45,
            "o.ivanenko@example.com",
            {"Математика", "Фізика"},
        ),
        Teacher(
            "Марія",
            "Петренко",
            38,
            "m.petrenko@example.com",
            {"Хімія"},
        ),
        Teacher(
            "Сергій",
            "Коваленко",
            50,
            "s.kovalenko@example.com",
            {"Інформатика", "Математика"},
        ),
        Teacher(
            "Наталія",
            "Шевченко",
            29,
            "n.shevchenko@example.com",
            {"Біологія", "Хімія"},
        ),
        Teacher(
            "Дмитро",
            "Бондаренко",
            35,
            "d.bondarenko@example.com",
            {"Фізика", "Інформатика"},
        ),
        Teacher(
            "Олена",
            "Гриценко",
            42,
            "o.grytsenko@example.com",
            {"Біологія"},
        ),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")

        for teacher in schedule:
            print(
                f"{teacher.first_name} "
                f"{teacher.last_name}, "
                f"{teacher.age} років, "
                f"email: {teacher.email}"
            )

            print(
                "   Викладає предмети: "
                + ", ".join(
                    sorted(teacher.assigned_subjects)
                )
            )

            print()

    else:
        print(
            "Неможливо покрити всі предмети "
            "наявними викладачами."
        )
