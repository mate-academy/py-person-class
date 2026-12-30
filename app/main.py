
class Person:
    people: dict[str, "Person"] = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

        Person.people[name] = self


def create_person_list(people: list[dict]) -> list[Person]:
    Person.people.clear()

    person_list = []

    for person_data in people:
        person = Person(
            name=person_data["name"],
            age=person_data["age"]
        )
        person_list.append(person)

    for person_data, person in zip(people, person_list):
        if person_data.get("wife") is not None:
            person.wife = Person.people[person_data["wife"]]

        if person_data.get("husband") is not None:
            person.husband = Person.people[person_data["husband"]]

    return person_list
