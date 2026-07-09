from dataclasses import dataclass

@dataclass
class Cliente:
    nombre: str
    correo: str
    id_cliente: int

    def __post_init__(self):
        if not self.nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        if "@" not in self.correo:
            raise ValueError("El correo no tiene un formato válido")
        if self.id_cliente <= 0:
            raise ValueError("El ID debe ser un número positivo")

    def __str__(self) -> str:
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Correo: {self.correo}"