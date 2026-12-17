# --- Functions --- #

def compare(obj1: dict | object, obj2: dict | object, ignore=None) -> bool:
    def object_to_dict(obj) -> dict[str, Any]:
        """Convert an object's __slots__ to a dictionary."""
        if hasattr(obj, "__dict__"):
            return obj.__dict__

        result = {}
        for cls in type(obj).__mro__:
            if not hasattr(cls, '__slots__'):
                continue
            for slot in cls.__slots__:
                if not hasattr(obj, slot):
                    continue
                result[slot] = getattr(obj, slot)
        return result

    d1 = obj1
    if not isinstance(obj1, dict):
        d1 = object_to_dict(obj1)

    d2 = obj2
    if not isinstance(obj2, dict):
        d2 = object_to_dict(obj2)
        
    ignore = ignore or set()
    keys = (d1.keys() & d2.keys()) - ignore
    return all(d1[key] == d2[key] for key in keys)
