class Person:
    people: dict[str, "Person"] = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(
    people: list[dict[str, str | int | None]],
) -> list[Person]:
    person_list = [
        Person(person["name"], person["age"])
        for person in people
    ]

    for data, person in zip(people, person_list):
        for relationship in ("wife", "husband"):
            spouse_name = data.get(relationship)
            if spouse_name is not None:
                setattr(person, relationship, Person.people[spouse_name])

    return person_list
