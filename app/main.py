class Person:
    people: dict[str, "Person"] = {}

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
        for spouse_key in ("wife", "husband"):
            spouse_name = person_dict.get(spouse_key)
            if spouse_name is not None:
                spouse = Person.people[spouse_name]
                setattr(person_instance, spouse_key, spouse)

    return person_list
