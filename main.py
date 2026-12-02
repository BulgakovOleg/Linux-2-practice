students_db = [
    {"id": 1, "name": "Алексей", "grades": [5, 4, 5, 3]},
    {"id": 2, "name": "Мария", "grades": [4, 5, 4]},
    {"id": 3, "name": "Иван", "grades": []},
    {"id": 4, "name": "Ольга", "grades": [3, 2, 3, "4"]},
]


def get_average_grade(student):
    grades = [
        grade
        for grade in student.get("grades", [])
        if isinstance(grade, (int, float)) and not isinstance(grade, bool)
    ]
    if not grades:
        return 0
    return sum(grades) / len(grades)



def find_student_by_id(student_id):
    # Ищет студента по ID
    if isinstance(student_id, str):
        try:
            student_id = int(student_id)
        except ValueError:
            return None

    for student in students_db:
        if student["id"] == student_id:
            return student
    return None


def add_new_student(name, grades_str):
    # Добавляет нового студента. Оценки передаются строкой через запятую (например: '4,5,3')
    try:
        grades = [int(g.strip()) for g in grades_str.split(",")]
    except ValueError:
        print("Ошибка ввода. Введите целые оценки через запятую (например, 4,5,3).")
        return

    max_id = max((student["id"] for student in students_db), default=0)
    new_id = max_id + 1
    new_student = {"id": new_id, "name": name, "grades": grades}
    students_db.append(new_student)
    print(f" Студент {name} успешно добавлен с ID {new_id}!")

def delete_student(student_id):
    student = find_student_by_id(student_id)
    if student is None:
        print("Студент не найден")
        return

    students_db.remove(student)
    print(f"Студент {student['name']} удалён.")

def print_report():
    # Выводит красивый отчет по всем студентам
    print("\n--- ОТЧЕТ УСПЕВАЕМОСТИ ---")
    for student in students_db:
        avg = get_average_grade(student)
        print(f"[{student['id']}] {student['name']} | Средний балл: {avg:.2f}")


def main():
    while True:
        print("\n Меню:")
        print("1. Показать отчет")
        print("2. Найти студента по ID")
        print("3. Добавить студента")
        print("4. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            print_report()
        elif choice == "2":
            sid = input("Введите ID студента: ")
            student = find_student_by_id(sid)
            if student:
                print(f"Найдено: {student['name']}, Оценки: {student['grades']}")
            else:
                print("Студент не найден")
        elif choice == "3":
            name = input("Имя студента: ")
            grades = input("Оценки через запятую (например: 4,5,3): ")
            add_new_student(name, grades)
        elif choice == "4":
            break
        else:
            print("Неверный пункт меню")


if __name__ == "__main__":
    main()
