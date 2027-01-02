class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    persons_list = []
    for person_obj in people:
        person = Person(name=person_obj["name"], age=person_obj["age"])
        persons_list.append(person)

    for person_obj in people:
        person = Person.people[person_obj["name"]]
        if person_obj.get("wife"):
            person.wife = Person.people[person_obj["wife"]]
        elif person_obj.get("husband"):
            person.husband = Person.people[person_obj["husband"]]

    return persons_list
