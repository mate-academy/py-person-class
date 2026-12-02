class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    person_list = [Person(item["name"], item["age"]) for item in people]

    for person, item in zip(person_list, people):
        for relation in ("wife", "husband"):
            partner_name = item.get(relation)
            if partner_name is not None:
                setattr(person, relation, Person.people[partner_name])

    return person_list
