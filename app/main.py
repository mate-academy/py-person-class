class Person:
    people: dict = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    person_list = []

    for person in people:
        name = person["name"]
        age = person["age"]

        new_person = Person(name, age)

        person_list.append(new_person)

    for person_dict in people:
        name = person_dict["name"]

        current_person = Person.people[name]

        wife_name = person_dict.get("wife")
        husband_name = person_dict.get("husband")

        if wife_name:
            wife_object = Person.people[wife_name]
            current_person.wife = wife_object

        elif husband_name:
            husband_object = Person.people[husband_name]
            current_person.husband = husband_object

    return person_list
