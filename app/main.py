from __future__ import annotations
from typing import Optional


class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        self.wife: Optional[Person] = None
        self.husband: Optional[Person] = None
        Person.people[name] = self


def create_person_list(people: list[dict]) -> list[Person]:
    person_list = [
        Person(person["name"], person["age"]) for person in people
    ]

    for person_dict, person_obj in zip(people, person_list):
        if person_dict.get("wife"):
            person_obj.wife = Person.people[person_dict["wife"]]
        elif person_dict.get("husband"):
            person_obj.husband = Person.people[person_dict["husband"]]
        else:
            attr = "wife" if "wife" in person_dict else "husband"
            delattr(person_obj, attr)

    return person_list
