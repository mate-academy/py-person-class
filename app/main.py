class Person:
    # write your code here
    people={}
    def __init__(self, name: str, age: int, wife: str=None, husband: str=None):
        self.name = name
        self.age = age
        self.wife = wife
        self.husband = husband
        Person.people[self.name] = self

def create_person_list(people: list) -> list:
    # write your code here
    result= []
    for person in people:
        result.append(Person(person['name'], person['age'], person.get('wife'), person.get('husband')))
    return result
