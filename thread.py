import threading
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

t1 = threading.Thread(target =printdigits, args=(list1,))
t1.start()
t2 = threading.Thread(target =printletters, args=(list2,))
t2.start()