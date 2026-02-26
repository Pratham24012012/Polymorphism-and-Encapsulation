class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        pass

    def make_sound(self):
        pass


class Dog(Animal):
    def info(self):
        print(f"I am a dog. My name is {self.name} and I am {self.age} years old.")

    def make_sound(self):
        print("Woof! Woof!")


class Cat(Animal):
    def info(self):
        print(f"I am a cat. My name is {self.name} and I am {self.age} years old.")

    def make_sound(self):
        print("Meow! Meow!")


# Creating objects
dog1 = Dog("Buddy", 3)
cat1 = Cat("Whiskers", 2)

# Polymorphism in action
for animal in (dog1, cat1):
    animal.info()
    animal.make_sound()
    print()