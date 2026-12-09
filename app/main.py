class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list[dict]) -> list[Person]:
    person_list = [
        Person(person["name"], person["age"])
        for person in people
    ]

    for person_dict, person_instance in zip(people, person_list):
        if person_dict.get("wife") is not None:
            person_instance.wife = Person.people[person_dict["wife"]]
        elif person_dict.get("husband") is not None:
            person_instance.husband = Person.people[person_dict["husband"]]

    return person_list

