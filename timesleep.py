import time
list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c', 'd', 'e']

def printdigits(list1):
    for i in list1:
        print(i)
        time.sleep(1)  # Sleep for 1 second between prints

def printletters(list2):
    for j in list2:
        print(j)
        time.sleep(1)  # Sleep for 1 second between prints

printdigits(list1)
printletters(list2)