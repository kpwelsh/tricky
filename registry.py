import threading

# Central registry with implicit behavior
_REGISTRY = {}
_CONTEXT = threading.local()

def current():
    return getattr(_CONTEXT, "active", None)

def activate(name):
    _CONTEXT.active = name

def register(category, name, obj):
    _REGISTRY.setdefault(category, {})
    _REGISTRY[category][name] = obj

def resolve(category):
    active = current()
    bucket = _REGISTRY.get(category, {})
    if active in bucket:
        return bucket[active]
    # fallback logic depends on insertion order
    for v in bucket.values():
        return v
    return None
