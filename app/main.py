class Person:
    people = {}

    def __init__(self,
                 name: str,
                 age: int) -> None:
        Person.people[name] = self
        self.name = name
        self.age = age


def create_person_list(people: list) -> list:
    person_list = []
    for person_data in people:
        person_list.append(
            Person(person_data["name"], person_data["age"])
        )
    for person_data, person in zip(people, person_list):
        partner_name = person_data.get("wife")
        if partner_name is not None:
            person.wife = Person.people[partner_name]
        partner_name = person_data.get("husband")
        if partner_name is not None:
            person.husband = Person.people[partner_name]
    return person_list
