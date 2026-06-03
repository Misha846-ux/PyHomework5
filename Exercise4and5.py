class Employer:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def Print(self):
        print("This is Employer class")
    
    def __str__(self):
        return f"{self.__class__.__name__}: {self.name}, Age: {self.age}"

    def __int__(self):
        return self.age


class President(Employer):
    def Print(self):
        print(f"I'm the President!!!!!")


class Manager(Employer):
    def Print(self):
        print(f"I'm a Manager and you are a nobody")


class Worker(Employer):
    def Print(self):
        print(f"I'm a Worker please, don't fire me")

president = President("Іван", 55)
print(president)