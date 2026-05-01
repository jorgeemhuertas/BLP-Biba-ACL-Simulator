class User:
    def __init__(self, username, role, level):
        self.username = username
        self.role = role
        self.level = level  # 1: Visitante, 2: Empleado, 3: Admin
