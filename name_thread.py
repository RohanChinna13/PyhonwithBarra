import time, threading
print("Opened Vs Code")
def coding():
    print(f"Hello from {threading.current_thread().name} !")
    for i in range(5):
        print("Coding")
        time.sleep(1)

def errorcheck():
    print(f"Hello from {threading.current_thread().name} !")
    for i in range(5):
        print("Error Checking")
        time.sleep(1)

def autosave():
    print(f"Hello from {threading.current_thread().name} !")
    for i in range(5):
        print("Autosaving")
        time.sleep(1)
# Create threads
thread1 = threading.Thread(target=coding, name="Coder")
thread2 = threading.Thread(target=errorcheck, name ="error")
thread3 = threading.Thread(target=autosave, name="saver")
# Start threads
thread1.start()
thread2.start()
thread3.start()
thread1.join()
thread2.join()
thread3.join()
print("Closed Vs Code")