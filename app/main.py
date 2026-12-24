class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    persons = [
        Person(
            name=persons_data["name"],
            age=persons_data["age"],
        )
        for persons_data in people
    ]

    for persons_data, person in zip(people, persons):
        wife_name = persons_data.get("wife")
        husband_name = persons_data.get("husband")
        if wife_name is not None:
            person.wife = Person.people[wife_name]
        if husband_name is not None:
            person.husband = Person.people[husband_name]

    return persons
