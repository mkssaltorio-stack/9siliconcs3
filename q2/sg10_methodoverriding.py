
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, "is eating.")

    def make_sound(self):
        print(self.name, "makes a sound.")


class Lion(Animal):
    def eat(self):
        print(self.name, "eats fresh meat.")

    def make_sound(self):
        print(self.name, "roars loudly!")


class Elephant(Animal):
    def eat(self):
        print(self.name, "eats grass and fruits.")

    def make_sound(self):
        print(self.name, "trumpets!")


class Monkey(Animal):
    def eat(self):
        print(self.name, "eats bananas.")

    def make_sound(self):
        print(self.name, "chatters!")


king_lion = Lion("Simba")
big_elephant = Elephant("Dumbo")
playful_monkey = Monkey("George")


# Putting the objects in a list
zoo_animals = [king_lion, big_elephant, playful_monkey]

# Calling the overridden methods using a loop
for creature in zoo_animals:
    creature.make_sound()
    creature.eat()
    print("-----")
