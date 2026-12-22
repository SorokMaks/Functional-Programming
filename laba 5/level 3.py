def average_age(students: list[dict]) -> Optional[float]:
    age_sum, count = reduce(
        lambda acc, person: (acc[0] + person["age"], acc[1] + 1),
        students,
        (0, 0),  
    )
    return age_sum / count if count else None  

students = [
    {"name": "Анна", "age": 20, "grade": 4.5},
    {"name": "Борис", "age": 22, "grade": 3.8},
    {"name": "Виктор", "age": 19, "grade": 4.2},
    {"name": "Галина", "age": 21, "grade": 4.9},
    {"name": "Дмитрий", "age": 23, "grade": 3.5},
]
