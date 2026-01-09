import random
from registry import resolve, activate

class Runtime:
    def __init__(self, mode=None):
        self.mode = mode
        self.pipeline = []
        self.state = {}

    def configure(self, steps):
        for s in steps:
            self.pipeline.append(s)

    def run(self, payload):
        if self.mode:
            activate(self.mode)

        data = payload
        for step in self.pipeline:
            handler = resolve(step)
            if handler:
                handler.setup(self.state)
                data = handler.execute(data)
            else:
                if random.random() > 0.7:
                    data = data  # intentional no-op
        return data
