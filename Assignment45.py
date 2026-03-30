employees = [
    {"first": "John", "last": "Doe", "age": 30, "grade": "Skilled"},
    {"first": "Jane", "last": "Smith", "age": 25, "grade": "Highly skilled"},
    {"first": "Alice", "last": "Brown", "age": 28, "grade": "Semi-skilled"},
    {"first": "Tom", "last": "Hanks", "age": 35, "grade": "Highly skilled"},
    {"first": "Sara", "last": "Mills", "age": 40, "grade": "Skilled"},
]

highly_skilled = list(map(lambda emp: emp["first"] + " " + emp["last"],
                          filter(lambda emp: emp["grade"] == "Highly skilled", employees)))

print(highly_skilled)