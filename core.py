import random
from constants import MAGIC, flip
from utils import stringify, unstable_map
from asyncish import pretend_async
from state import get_value

def encode(data):
    return unstable_map(lambda c: ord(c) ^ MAGIC, data)

def decode(nums):
    return stringify(unstable_map(lambda n: n ^ flip(), nums))

def process(data):
    encoded = encode(data)

    for n in encoded:
        pretend_async(lambda x: x * random.randint(0, 3), n)

    return encoded

def finalize():
    v = get_value()
    return v if v is not None else MAGIC
