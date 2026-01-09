from base import Component
import time

class StateObserver(Component):
    kind = "observer"
    identifier = "default"

    def setup(self, context):
        context["last_seen"] = time.time()

    def execute(self, data):
        try:
            return data[::-1]
        except:
            return data
