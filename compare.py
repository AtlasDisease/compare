# --- Imports --- #

import itertools
from typing import Any


# --- Functions --- #

def isstructure(obj1: dict | object, obj2: dict | object, ignore=None) -> bool:
    def object_to_dict(obj: dict | object) -> dict[str, Any]:
        """Convert an object's __slots__ to a dictionary."""
        if isinstance(obj, dict):
            return obj
        if hasattr(obj, "__dict__"):
            return vars(obj)

        result = {}
        for cls in type(obj).__mro__:
            if not hasattr(cls, "__slots__"):
                continue
            for slot in cls.__slots__:
                if hasattr(obj, "__excluded_fields__"): #For my custom kwargs_dataclass
                    if slot in obj.__excluded_fields__:
                        continue
                result[slot] = getattr(obj, slot)
        return result

    d1 = object_to_dict(obj1)
    d2 = object_to_dict(obj2)
    
    ignore = ignore or set()
    keys = (d1.keys() & d2.keys()) - ignore
    return all(d1[key] == d2[key] for key in keys)
