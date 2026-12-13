class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    person_list = [Person(person.get("name"),
                          person.get("age")) for person in people]
    for index in range(len(people)):
        if people[index].get("wife") is not None:
            person_list[index].wife = Person.people[people[index].get("wife")]
        elif people[index].get("husband") is not None:
            person_list[index].husband = (
                Person.people)[people[index].get("husband")]
    return person_list
