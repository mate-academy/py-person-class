class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    person_list = [
        Person(person["name"], person["age"]) for person in people
    ]

    for person_dict, person_obj in zip(people, person_list):
        wife_name = person_dict.get("wife")
        husband_name = person_dict.get("husband")

        if wife_name is not None:
            setattr(person_obj, "wife", Person.people[wife_name])
        elif husband_name is not None:
            setattr(person_obj, "husband", Person.people[husband_name])

    return person_list
