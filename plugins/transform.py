from base import Component
import random

class TextTransformer(Component):
    kind = "transform"
    identifier = "text"

    def setup(self, context):
        context.setdefault("counter", 0)
        context["counter"] += 1

    def execute(self, data):
        if not isinstance(data, str):
            return data

        out = ""
        for i, c in enumerate(data):
            if i % 2 == 0:
                out += chr(ord(c) ^ (self._shift(i)))
            else:
                out += c
        return out

    def _shift(self, i):
        return (i * 3 + random.randint(0, 5)) % 255
