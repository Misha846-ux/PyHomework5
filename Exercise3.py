class Pet:
    def __init__(self, name: str, characteristic: str):
        self.name = name
        self.characteristic = characteristic

    def Sound(self):
        print("Pet sound")

    def Show(self):
        print(f"{self.name} {self.characteristic}")

    def Type(self):
        print("Just a pet")


class Dog(Pet):
    def Sound(self):
        print("Gav-gav")

    def Type(self):
        print("Dog")


class Cat(Pet):
    def Sound(self):
        print("Miau-miau")

    def Type(self):
        print("Cat")


class Parrot(Pet):
    def Sound(self):
        print("You are a loser brooooooo")

    def Type(self):
        print("Parrot")


class Hamster(Pet):
    def Sound(self):
        print("Pip-pip")

    def Type(self):
        print("Hamster")