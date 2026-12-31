class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[self.name] = self


def create_person_list(people: list) -> list:
    result_list = []
    for person in people:
        person = Person(person["name"], person["age"])
        result_list.append(person)

    for person in people:
        if person.get("wife") is not None:
            Person.people[person["name"]].wife = (
                Person.people[person["wife"]]
            )
        if person.get("husband") is not None:
            Person.people[person["name"]].husband = (
                Person.people[person["husband"]]
            )
    return result_list
