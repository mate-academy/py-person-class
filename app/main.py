class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        self.people[self.name] = self


def create_person_list(people: list) -> list:
    person_list = []
    for person in people:
        new_person = Person(person["name"], person["age"])
        person_list.append(new_person)

    # to add a spause
    for person in people:
        if person.get("wife"):
            print(person["wife"])
            current_person = Person.people[person["name"]]
            spouse = Person.people[person["wife"]]
            current_person.wife = spouse
        if person.get("husband"):
            current_person = Person.people[person["name"]]
            spouse = Person.people[person["husband"]]
            current_person.husband = spouse
    return person_list
