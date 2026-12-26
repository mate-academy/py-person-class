class Person:
    people = []

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people.append(self)


def create_person_list(people: list) -> list:
    Person.people = []
    for name, age in people:
        Person(name, age)
    return Person.people
