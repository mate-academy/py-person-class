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
        person_obj = None
        if dict_person_name in Person.people.keys():
            person_obj = Person.people[dict_person_name]
            person_obj.age = dict_person_age
        else:
            person_obj = Person(dict_person_name, dict_person_age)

        wife_name = person.get("wife")
        if wife_name is not None:
            if Person.people.get(wife_name) is None:
                person_obj.wife = Person(wife_name)
            else:
                person_obj.wife = Person.people.get(wife_name)
        husband_name = person.get("husband")
        if husband_name is not None:
            if Person.people.get(husband_name) is None:
                person_obj.husband = Person(husband_name)
            else:
                person_obj.husband = Person.people.get(husband_name)
        list_of_objects.append(person_obj)

    return list_of_objects
