class Department:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class StudentGroup:
    def __init__(self, id, name, student_count, department_id):
        self.id = id
        self.name = name
        self.student_count = student_count
        self.department_id = department_id


class GroupDepartment:
    def __init__(self, group_id, department_id):
        self.group_id = group_id
        self.department_id = department_id


# Тестовые данные
departments = [
    Department(1, "Кафедра Информатики"),
    Department(2, "Кафедра Математики"),
    Department(3, "Кафедра Физики")
]

groups = [
    StudentGroup(1, "ИТ-1", 25, 1),
    StudentGroup(2, "ИТ-2", 30, 1),
    StudentGroup(3, "МАТ-1", 20, 2),
    StudentGroup(4, "ФИЗ-1", 15, 3),
    StudentGroup(5, "ФИЗ-2", 18, 3)
]

group_departments = [
    GroupDepartment(1, 1),
    GroupDepartment(2, 1),
    GroupDepartment(3, 2),
    GroupDepartment(4, 3),
    GroupDepartment(5, 3),
    GroupDepartment(1, 2),  # Группа ИТ-1 также связана с Кафедрой Математики
    GroupDepartment(3, 1)  # Группа МАТ-1 также связана с Кафедрой Информатики
]


def main():
    print("Запрос 1: Список кафедр с количеством групп (один-ко-многим)")
    dep_group_count = [
        (d.name, len([g for g in groups if g.department_id == d.id]))
        for d in departments
    ]

    for dep_name, count in dep_group_count:
        print(f"{dep_name}: {count} групп(ы)")

    print("\nЗапрос 2: Группы с количеством студентов больше 20 и их кафедры")
    large_groups = [
        (g.name, g.student_count, next(d.name for d in departments if d.id == g.department_id))

        for g in groups if g.student_count > 20
    ]

    for group_name, count, dep_name in large_groups:
        print(f"Группа {group_name} (студентов: {count}) -> Кафедра {dep_name}")

    print("\nЗапрос 3: Список кафедр и их групп (многие-ко-многим)")
    dep_groups_many = [
        (d.name, [g.name for g in groups if any(gd.group_id == g.id and gd.department_id == d.id for gd in group_departments)])
        for d in departments
    ]

    for dep_name, group_list in dep_groups_many:
        print(f"{dep_name}: {', '.join(group_list)}")


if __name__ == "__main__":
    main()
