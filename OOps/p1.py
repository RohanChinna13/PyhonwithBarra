class Mentor:
    def define_states(self):
        self.name = "John"
        self.age = 35
        self.salary = 50000

    def teach(self):
        print("Mentor is teaching")

    def guide(self):
        print("Mentor is guiding")

m = Mentor()
m.teach()
m.guide()
m.define_states()
print(f"Name: {m.name}, Age: {m.age}, Salary: {m.salary}")