class Person:
    people: dict[str, "Person"] = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list[dict]) -> list[Person]:
    person_list = [Person(person["name"], person["age"]) for person in people]

    for person, person_dict in zip(person_list, people):
        if person_dict.get("wife") is not None:
            person.wife = Person.people[person_dict["wife"]]
        if person_dict.get("husband") is not None:
            person.husband = Person.people[person_dict["husband"]]

    return person_list
