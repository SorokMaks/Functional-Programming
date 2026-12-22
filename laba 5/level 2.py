def select_good_students(students: list[dict]) -> list[dict]:
    return list(filter(lambda person: 4.0 < person.get("grade", 0), students))
