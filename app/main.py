class Person:
    people = {}

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(people: list) -> list:
    # write your code here
    person_list = []
    for person_data in people:
        person_list.append(Person(person_data["name"], person_data["age"]))
    for index in range(len(people)):
        person_data = people[index]
        person = person_list[index]
        if person_data.get("wife") is not None:
            person.wife = Person.people[person_data["wife"]]
        if person_data.get("husband") is not None:
            person.husband = Person.people[person_data["husband"]]
    return person_list
