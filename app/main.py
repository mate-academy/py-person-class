class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    persons = []
    for person in people:
        persons.append(Person(person["name"], person["age"]))
    for person in people:
        wife_name = person.get("wife")
        if wife_name is not None:
            person_instance = Person.people[person["name"]]
            person_instance.wife = Person.people[wife_name]
        husband_name = person.get("husband")
        if husband_name is not None:
            person_instance = Person.people[person["name"]]
            person_instance.husband = Person.people[husband_name]
    return persons
