# noinspection PyTypeChecker
class Person:

    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    list_person = []
    for person in people:
        list_person.append(Person(person["name"], person["age"]))

    for person in list_person:
        for one_human in people:
            if (person.name == one_human["name"]
                    and any(one_human.get(key)
                            for key in ("wife", "husband"))):
                if one_human.get("wife"):
                    person.wife = Person.people[one_human["wife"]]
                elif one_human.get("husband"):
                    person.husband = Person.people[one_human["husband"]]
                break
    return list_person
