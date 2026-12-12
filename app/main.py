class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    person_instances = []

    for person_data in people:
        person_instance = Person(person_data["name"], person_data["age"])
        person_instances.append(person_instance)

    for person_data in people:
        person_instance = Person.people[person_data["name"]]

        wife_name = person_data.get("wife")
        if wife_name is not None:
            person_instance.wife = Person.people[wife_name]

        husband_name = person_data.get("husband")
        if husband_name is not None:
            person_instance.husband = Person.people[husband_name]

    return person_instances
