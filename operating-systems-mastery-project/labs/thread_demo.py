"""Basic Python threading demonstration."""
import threading
import time

def worker(name):
    for step in range(1, 4):
        print(f"{name}: working on step {step}")
        time.sleep(0.5)

def main():
    first = threading.Thread(target=worker, args=("Thread-A",))
    second = threading.Thread(target=worker, args=("Thread-B",))

    first.start()
    second.start()

    first.join()
    second.join()
    print("Both threads have finished.")

if __name__ == "__main__":
    main()
