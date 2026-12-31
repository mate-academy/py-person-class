class Person:
    people: dict[str, "Person"] = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list[dict]) -> list[Person]:
    person_list = []
    for person_data in people:
        person = Person(person_data["name"], person_data["age"])
        person_list.append(person)

    for i in range(len(person_list)):
        person_data = people[i]

        wife_name = person_data.get("wife")
        if wife_name is not None:
            person_list[i].wife = Person.people[wife_name]

        husband_name = person_data.get("husband")
        if husband_name is not None:
            person_list[i].husband = Person.people[husband_name]

    return person_list
