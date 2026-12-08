
import multiprocessing
import time
import random

def do_this():
    time.sleep(random.random())
    now = time.time()
    time_str = time.asctime(time.localtime(now))
    print("Current time is", time_str)

if __name__ == "__main__":
    PROCESSES = 3

    for num in range(PROCESSES):
        p = multiprocessing.Process(target=do_this)
        p.start()
