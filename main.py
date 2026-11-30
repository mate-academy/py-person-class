
class Person:
    people = {}
    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.people[name] = self


def create_person_list(peoples :list) -> list:
    persons_list = []
    for data in peoples:
        persons_list.append(Person(data["name"], data["age"]))

    for data in peoples:
        person = Person.people[data["name"]]
        partner_name = data.get("wife")
        if partner_name is not None:
            person.wife = Person.people[partner_name]

    for data in peoples:
        person = Person.people[data["name"]]
        partner_name = data.get("husband")
        if partner_name is not None:
            person.husband = Person.people[partner_name]
    return persons_list

people = [
    {"name": "Ross", "age": 30, "wife": "Rachel"},
    {"name": "Joey", "age": 29, "wife": None},
    {"name": "Rachel", "age": 28, "husband": "Ross"}
]

person_list = create_person_list(people)
print(person_list)

print(person_list[0].wife.name)
print(person_list[2].husband.name)


print(isinstance(person_list[2], Person))
print(Person.people)