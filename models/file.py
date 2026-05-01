class File:
    def __init__(self, name, level):
        self.name = name
        self.level = level
        self.acl = []  # usuarios con acceso
