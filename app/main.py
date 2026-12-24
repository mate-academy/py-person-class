class Person:
    people = {}

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

        Person.people[name] = self


def create_person_list(people: list) -> list:
    Person.people = {}

    person_list = []

    # Faza 1: Krijojmë të gjithë personat
    for person in people:
        new_person = Person(person["name"], person["age"])
        person_list.append(new_person)

    # Faza 2: Lidhim personat me bashkëshortët
    for person in people:
        name = person["name"]

        if person.get("wife") is not None:
            Person.people[name].wife = Person.people[person["wife"]]

        if person.get("husband") is not None:
            Person.people[name].husband = Person.people[person["husband"]]

    return person_list
