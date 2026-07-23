"""
Includes a FrozenDictWithAttrs type that is used to create immutable
dictionaries with attribute access.
"""


class FrozenDictWithAttrs(dict):
    def __init__(self, mapping):
        super().__init__(dict(mapping))

    def __getattr__(self, name):
        if name in self.data:
            return self.data[name]
        raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")

    def __setattr__(self, name, value):
        raise AttributeError(f"'{type(self).__name__}' object does not support attribute assignment")

    def __repr__(self):
        return f"{type(self).__name__}({self.data!r})"