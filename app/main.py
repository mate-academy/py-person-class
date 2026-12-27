class Person:

    people = {}

    def __init__(self, name: str, age: int | None = None) -> None:
        self.name = name
        self.age = age
        self.people[name] = self


def create_person_list(people: list[dict]) -> list:
    list_of_objects = []
    for person in people:
        dict_person_name = person["name"]
        dict_person_age = person["age"]

        existing_person = Person.people.get(dict_person_name)
        prsn_obj = existing_person or Person(dict_person_name, dict_person_age)

        wife_name = person.get("wife")
        if wife_name is not None:
            prsn_obj.wife = Person.people.get(wife_name) or Person(wife_name)

        husband_name = person.get("husband")
        if husband_name is not None:
            existing_husband = Person.people.get(husband_name)
            prsn_obj.husband = existing_husband or Person(husband_name)

        list_of_objects.append(prsn_obj)

    return list_of_objects
