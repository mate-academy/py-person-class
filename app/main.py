class Person:

    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list[dict]) -> list[Person]:

    people_list = []

    for info in people:
        person = Person(info["name"], info["age"])
        people_list.append(person)

    for info in people:

        person = Person.people[info["name"]]

        if info.get("wife") is not None:
            person.wife = Person.people[info["wife"]]

        if info.get("husband") is not None:
            person.husband = Person.people[info["husband"]]

    return people_list
