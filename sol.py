import tkinter as tk
from tkinter import messagebox

# Niveles de seguridad
SECURITY_LEVELS = {
    "Administrador": 3,
    "Empleado": 2,
    "Visitante": 1
}

OBJECT_LEVELS = {
    "Top Secret": 3,
    "Confidencial": 2,
    "Público": 1
}

# Bell-LaPadula Rules
def check_permission(user_level, file_level, action):
    if action == "leer":
        return user_level >= file_level  # No Read Up
    elif action == "escribir":
        return user_level <= file_level  # No Write Down
    return False

class ACLSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de ACL - Modelo Bell-LaPadula")

        # Widgets
        tk.Label(root, text="Usuario").grid(row=0, column=0, padx=10, pady=5)
        self.user_entry = tk.Entry(root)
        self.user_entry.grid(row=0, column=1, padx=10)

        tk.Label(root, text="Rol").grid(row=1, column=0)
        self.role_var = tk.StringVar(root)
        self.role_var.set("Empleado")
        tk.OptionMenu(root, self.role_var, *SECURITY_LEVELS.keys()).grid(row=1, column=1)

        tk.Label(root, text="Archivo").grid(row=2, column=0)
        self.file_var = tk.StringVar(root)
        self.file_var.set("Confidencial")
        tk.OptionMenu(root, self.file_var, *OBJECT_LEVELS.keys()).grid(row=2, column=1)

        tk.Label(root, text="Acción").grid(row=3, column=0)
        self.action_var = tk.StringVar(root)
        self.action_var.set("leer")
        tk.OptionMenu(root, self.action_var, "leer", "escribir").grid(row=3, column=1)

        tk.Button(root, text="Intentar Acceso", command=self.try_access).grid(row=4, column=0, columnspan=2, pady=10)

    def try_access(self):
        user = self.user_entry.get().strip()
        role = self.role_var.get()
        archivo = self.file_var.get()
        action = self.action_var.get()

        user_level = SECURITY_LEVELS[role]
        file_level = OBJECT_LEVELS[archivo]

        permitted = check_permission(user_level, file_level, action)

        if permitted:
            messagebox.showinfo("Acceso Permitido", f"{user} ({role}) puede {action} el archivo {archivo}.")
        else:
            messagebox.showwarning("Acceso Denegado", f"{user} ({role}) NO puede {action} el archivo {archivo}.")

# Ejecutar GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = ACLSimulatorApp(root)
    root.mainloop()
