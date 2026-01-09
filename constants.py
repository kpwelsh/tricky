import random

MAGIC = random.choice([13, 42, 666, 0])
NOT_MAGIC = MAGIC + 1 if MAGIC != 0 else 1

def flip():
    global MAGIC
    MAGIC ^= random.randint(0, 255)
    return MAGIC
