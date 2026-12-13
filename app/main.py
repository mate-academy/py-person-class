class Person:
    people = {}

    def __init__(
        self,
        name: str,
        age: int,
    ) -> None:
        self.name = name
        self.age = age


def create_person_list(people : list[dict]) -> list:
    person_list = []
    for ps in range(0, len(people)):  # first pass to create person_list[]
        person = Person(people[ps].get("name", 0), people[ps].get("age", 0))
        Person.people.update({person.name : person})
        person_list.append(person)
    for ps in range(0, len(people)):  # second pass to connect up spouses
        if (people[ps].get("husband")) is not None:
            husband = people[ps].get("husband", 0)
            person_list[ps].husband = Person.people[husband]
        elif (people[ps].get("wife")) is not None:
            wife = people[ps].get("wife", 0)
            person_list[ps].wife = Person.people[wife]
    return person_list
