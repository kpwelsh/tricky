# Entry point that looks innocent

import sys
from runtime import Runtime

# side-effect imports
import plugins.transform
import plugins.observer

def launch(input_data, profile=None):
    rt = Runtime(mode=profile)

    # pipeline is semantic, not functional
    rt.configure([
        "observer",
        "transform",
        "observer"
    ])

    return rt.run(input_data)

if __name__ == "__main__":
    data = sys.argv[1] if len(sys.argv) > 1 else "example"
    print(launch(data))
