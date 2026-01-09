
import random
from core import process, decode, finalize
from asyncish import wait_for_nothing
from state import set_value
import sys

def main(arg):
    if random.random() > 0.5:
        set_value(len(arg))

    processed = process(arg)

    if random.choice([True, False]):
        processed.reverse()

    wait_for_nothing()

    result = decode(processed)

    tail = finalize()
    try:
        return result + chr(tail % 256)
    except:
        return result

if __name__ == "__main__":
    data = sys.argv[1] if len(sys.argv) > 1 else "hello"
    print(main(data))
