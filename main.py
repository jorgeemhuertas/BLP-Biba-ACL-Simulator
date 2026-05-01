from models.user import User
from models.file import File
from simulation.simulate import simulate_access

# Crear usuarios
admin = User("admin", "Admin", 3)
empleado = User("juan", "Empleado", 2)
visitante = User("ana", "Visitante", 1)

# Crear archivos
file1 = File("top_secret.txt", 3)
file2 = File("confidential.txt", 2)
file3 = File("public.txt", 1)

# Simular accesos
simulate_access(empleado, file1, "read", "BLP")
simulate_access(visitante, file3, "read", "Biba")
simulate_access(admin, file2, "write", "BLP")
