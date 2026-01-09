from registry import register

class ComponentMeta(type):
    def __new__(mcls, name, bases, ns):
        cls = super().__new__(mcls, name, bases, ns)

        kind = ns.get("kind")
        identifier = ns.get("identifier", name.lower())

        if kind:
            register(kind, identifier, cls())

        return cls

class Component(metaclass=ComponentMeta):
    kind = None
    identifier = None

    def setup(self, context):
        pass

    def execute(self, data):
        return data
