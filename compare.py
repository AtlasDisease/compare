# --- Imports --- #

import itertools
from typing import Any


# --- Functions --- #

def compare(obj1: dict | object, obj2: dict | object, ignore=None) -> bool:
    def object_to_dict(obj: dict | object) -> dict[str, Any]:
        """Convert an object's __slots__ to a dictionary."""
        if isinstance(obj, dict):
            return obj
        if hasattr(obj, "__dict__"):
            return vars(obj)
        
        slots = itertools.chain.from_iterable(map(lambda cls: cls.__slots__,
                                                  filter(lambda cls: hasattr(cls, "__slots__"), type(obj).__mro__)))
        result = {slot: getattr(obj, slot) for slot in slots}
        return result

    d1 = object_to_dict(obj1)
    d2 = object_to_dict(obj2)
    
    ignore = ignore or set()
    keys = (d1.keys() & d2.keys()) - ignore
    return all(d1[key] == d2[key] for key in keys)
