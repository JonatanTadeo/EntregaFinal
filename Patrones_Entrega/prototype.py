import copy

# ------------------------------------------------
# PROTOTIPO
# ------------------------------------------------
class Personaje:
    def __init__(self, clase, nivel, habilidades):
        self.clase = clase
        self.nivel = nivel
        self.habilidades = habilidades  # lista que debe clonarse

    def __str__(self):
        return f"Clase: {self.clase} | Nivel: {self.nivel} | Habilidades: {self.habilidades}"

    def clonar(self):
        """
        Crea una copia profunda del personaje.
        deepcopy evita que la lista de habilidades sea compartida.
        """
        return copy.deepcopy(self)


# ------------------------------------------------
# CÓDIGO CLIENTE
# ------------------------------------------------

print("--- Creando Personaje Base (Prototipo) ---")
prototipo_guerrero = Personaje(
    clase="Guerrero",
    nivel=1,
    habilidades=["Espadazo", "Bloqueo"]
)
print(f"Original: {prototipo_guerrero}")

print("\n--- Generando Nuevos Personajes mediante Clonación ---")

# Clon sin cambiar nada
clon_1 = prototipo_guerrero.clonar()
print(f"Clon 1: {clon_1}")

# Clon modificado
clon_2 = prototipo_guerrero.clonar()
clon_2.nivel = 5
clon_2.habilidades.append("Golpe poderoso")
print(f"Clon 2 (modificado): {clon_2}")

print("\n--- Verificando que el prototipo NO cambia ---")
print(f"Prototipo después de modificaciones del clon: {prototipo_guerrero}")
