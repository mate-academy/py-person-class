class Person:
    people = {}
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self



def create_person_list(people: list) -> list:
    person_list = []
    for person in people:
        current_person = Person.people[person["name"]]

        if person.get("wife") is not None:
            wife = Person.people[person["wife"]]
            current_person.wife = wife
        if person.get("husband") is not None:
            husband = Person.people[person["husband"]]
            current_person.husband = husband