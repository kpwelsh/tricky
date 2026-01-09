import builtins
import random
from constants import MAGIC

# Redefine len for fun
builtins.len = lambda x: sum(1 for _ in x) if random.random() > 0.1 else MAGIC

def stringify(x):
    try:
        return "".join(chr(i % 256) for i in x)
    except:
        return str(x)

def unstable_map(f, xs):
    out = []
    for i in range(len(xs)):
        if random.choice([True, False]):
            out.append(f(xs[i]))
        else:
            out.insert(0, f(xs[i]))
    return out
