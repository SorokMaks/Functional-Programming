def describe_students(students: list[dict]) -> list[str]:
    describe = lambda person: "Имя: {name}, Оценка: {grade}".format_map(person)
    return list(map(describe, students))
