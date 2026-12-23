class Person:

    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:

    person_list = []

    for prsn in people:
        person = Person(prsn["name"], prsn["age"])
        person_list.append(person)

    for prsn in people:
        if "wife" in prsn and prsn["wife"]:
            wife = Person.people.get(prsn["wife"])
            pers = Person.people.get(prsn["name"])
            pers.wife = wife
            wife.husband = pers

        if "husband" in prsn and prsn["husband"]:
            husband = Person.people.get(prsn["husband"])
            pers = Person.people.get(prsn["name"])
            pers.husband = husband
            husband.wife = pers

    return person_list
