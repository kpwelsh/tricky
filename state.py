# Global mutable state, because why not
STATE = {
    "value": None,
    "history": [],
    "lock": None  # fake lock
}

def set_value(v):
    STATE["value"] = v
    STATE["history"].append(v)

def get_value():
    return STATE["value"]

def corrupt():
    if STATE["history"]:
        STATE["history"].pop(0)
