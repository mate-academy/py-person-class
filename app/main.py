class Person:
    people = {}

    def __init__(self, name: str, age: int | None = None) -> None:
        self.name = name
        self.age = age
        self.people[name] = self


def create_person_list(people: list[dict]) -> list:
    list_of_objects = []
    for person in people:
        person_name = person["name"]
        person_age = person["age"]

        persion_instance = Person.people.get(person_name)
        current_person = persion_instance or Person(person_name, person_age)

        wife_name = person.get("wife")
        if wife_name is not None:
            current_person.wife = Person.people.get(wife_name) or Person(wife_name)

        husband_name = person.get("husband")
        if husband_name is not None:
            existing_husband = Person.people.get(husband_name)
            current_person.husband = existing_husband or Person(husband_name)

        list_of_objects.append(current_person)

    return list_of_objects
