class Person:
    people: dict[str, Person] = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    person_list = []
    for men_women in people:
        person = Person(men_women["name"], men_women["age"])
        person_list.append(person)
    for i in range(len(person_list)):
        if "wife" in people[i] and people[i]["wife"] is not None:
            person_list[i].wife = Person.people[people[i]["wife"]]
        if "husband" in people[i] and people[i]["husband"] is not None:
            person_list[i].husband = Person.people[people[i]["husband"]]
    return person_list
