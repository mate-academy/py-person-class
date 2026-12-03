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
        if person_dict.get("wife"):
            wife_name = person_dict["wife"]
            setattr(person_obj, "wife", Person.people[wife_name])
        elif person_dict.get("husband"):
            husband_name = person_dict["husband"]
            setattr(person_obj, "husband", Person.people[husband_name])

    return person_list
