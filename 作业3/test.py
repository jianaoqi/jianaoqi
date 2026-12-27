class Animal:
    def __init__(self):
        self.name = "Animal"
        self.num = 3

    def say(self):
        print("The animal say it is Animal")

    def __eq__(self, value):
        return self.num == value.num


class Cat(Animal):
    def __init__(self):
        super().__init__()
        self.name = "Cat"
        self.num = 1

    def say(self):
        print("The animal say it is Cat")


class Dog(Animal):
    def __init__(self):
        super().__init__()
        self.name = "Dog"
        self.num = 1

    def say(self):
        print("The animal say it is Dog")

    def get(self):
        return self.name


def animal_say(animal: Animal):
    animal.say()


if __name__ == "__main__":
    cat = Cat()
    dog = Dog()
    print(cat == dog)