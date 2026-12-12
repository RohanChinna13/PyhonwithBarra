class AgeError(Exception):
    pass


def check_voting_age(age):
    age = int(age)
    if age < 18:
        raise AgeError("Age must be 18 or older to vote.")
    print("You are eligible to vote.")


try:
    user_input = input("Enter your age: ")
    check_voting_age(user_input)
except AgeError as e:
    print(f"Custom Error Caught: {e}")
except ValueError:
    print("Error: Please enter a valid number.")