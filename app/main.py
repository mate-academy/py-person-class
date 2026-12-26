class Person:
    alive = True

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age


jack = Person("Jack", 22)
stephan = Person("Stephan", 21)
ivan = Person("Ivan", 32)
