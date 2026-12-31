class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    result = []

    for person in people:
        result.append(Person(person["name"], person["age"]))

    for person, instance in zip(people, result):
        for key in ("wife", "husband"):
            if person.get(key) is not None:
                setattr(instance, key, Person.people[person[key]])

    return result
