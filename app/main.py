class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.resister_person(name, self)

    @classmethod
    def resister_person(cls, username: str, person: "Person" = None) -> None:
        cls.people[username] = person

    def add_wife(self, wife: "Person") -> None:
        self.wife = wife

    def add_husband(self, husband: "Person") -> None:
        self.husband = husband


def create_person_list(people: list) -> list:
    result = []

    for person in people:
        result.append(Person(person["name"], person["age"]))

    for person in people:
        person = Person.people[person["name"]]

        if person.get("wife") is not None:
            person.add_wife(Person.people[person["wife"]])

        if person.get("husband") is not None:
            person.add_husband(Person.people[person["husband"]])

    return result
