class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list[dict]) -> list[Person]:
    # First pass: create all Person instances so they are registered in Person.people
    person_list = [
        Person(person_data["name"], person_data["age"])
        for person_data in people
    ]

    # Second pass: link wife/husband attributes if they exist and are not None
    for person_data, person_instance in zip(people, person_list):
        if person_data.get("wife") is not None:
            person_instance.wife = Person.people[person_data["wife"]]
        if person_data.get("husband") is not None:
            person_instance.husband = Person.people[person_data["husband"]]

    return person_list
