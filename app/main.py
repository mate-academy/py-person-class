class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list[dict]) -> list[Person]:
    person_list = [
        Person(person["name"], person["age"])
        for person in people
    ]

    for data, person in zip(people, person_list):
        if data.get("wife") is not None:
            person.wife = Person.people[data["wife"]]

        if data.get("husband") is not None:
            person.husband = Person.people[data["husband"]]

    return person_list
