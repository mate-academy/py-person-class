class Person:
    # write your code here
    people = {}
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        Person.people[self.name] = self

def create_person_list(people: list) -> list:
    # write your code here
    result = []
    for person in people:
        cur = Person(person['name'], person['age'])
        if  person.get('wife') is not None:
            cur.wife = person.get('wife')
        elif person.get('husband') is not None:
            cur.husband = person.get('husband')
        result.append(cur)
    return result
