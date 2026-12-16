class Employee:
    def __init__(self, name, age, company):
        self.name = name
        self.age = age
        self.company = company

class Developer(Employee):
    def skills(self):
        return f"{self.name} has python, java and sql skills."

    def coding(self):
        return f"{self.name} is coding in {self.company}."

class Tester(Employee):
    def skills(self):
        return f"{self.name} has testing and debugging skills."

    def testing(self):
        return f"{self.name} is testing in {self.company}."

d = Developer("John", 25, "Google")

print(d.skills())
print(d.coding())

t = Tester("Alice", 30, "Microsoft")
print(t.skills())
print(t.testing())



