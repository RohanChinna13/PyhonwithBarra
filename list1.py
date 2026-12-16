name_marks = [["Maria", 85], ["Raju", 90], ["Max", 60]]

filtered_names = list(filter(lambda name: name[0].startswith("M"), name_marks))
print(filtered_names)