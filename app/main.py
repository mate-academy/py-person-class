
class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[self.name] = self


def create_person_list(people: list) -> list:
    person_list = []
    for per in people:
        one_person = Person(per["name"], per["age"])
        person_list.append(one_person)

    for per in people:
        one_person = Person.people[per["name"]]
        if per.get("husband") is not None:
            one_person.husband = Person.people[per["husband"]]
        if per.get("wife") is not None:
            one_person.wife = Person.people[per["wife"]]
    return person_list
