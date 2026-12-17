class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    person_list = []

    # First loop: Create all Person objects
    for person in people:
        new_person = Person(person["name"], person["age"])
        person_list.append(new_person)

    # Second loop: Connect relationships
    for person_data, person_object in zip(people, person_list):
        if person_data.get("wife"):
            person_object.wife = Person.people[person_data["wife"]]

        if person_data.get("husband"):
            person_object.husband = Person.people[person_data["husband"]]

    return person_list
