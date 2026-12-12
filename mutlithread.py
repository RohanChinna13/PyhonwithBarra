import time, threading
print("Opened Vs Code")
def print_coding():
    for i in range(5):
        print("Coding")
        time.sleep(1)

def print_errorcheck():
    for i in range(5):
        print("Error Checking")
        time.sleep(1)

def print_autosave():
    for i in range(5):
        print("Autosaving")
        time.sleep(1)

# Create threads
thread1 = threading.Thread(target=print_coding)
thread2 = threading.Thread(target=print_errorcheck)
thread3 = threading.Thread(target=print_autosave)

# Start threads
thread1.start()
thread1.join()
thread2.start()
thread2.join()
thread3.start()
thread3.join()

print("Closed Vs Code")
# Wait for threads to complete
