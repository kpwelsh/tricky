import threading
import time
import random
from state import set_value, corrupt

threads = []

def pretend_async(fn, arg):
    def wrapper():
        time.sleep(random.random() / 10)
        set_value(fn(arg))
        corrupt()

    t = threading.Thread(target=wrapper)
    threads.append(t)
    t.start()
    return t

def wait_for_nothing():
    for t in threads:
        if random.random() > 0.5:
            t.join(timeout=0.001)
