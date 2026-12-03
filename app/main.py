class Person:
    people: dict[str, "Person"] = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[self.name] = self


def create_person_list(people: list[dict]) -> list[Person]:
    person_instances = [
        Person(name=person["name"], age=person["age"])
        for person in people
    ]

    for person_data in people:
        current_person = Person.people[person_data["name"]]
        for relation in ("wife", "husband"):
            spouse_name = person_data.get(relation)
            if spouse_name is not None:
                setattr(current_person, relation, Person.people[spouse_name])

    return person_instances
