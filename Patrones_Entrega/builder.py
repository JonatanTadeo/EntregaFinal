from abc import ABC, abstractmethod

# ------------------------------------------------
# 1. Producto (La Hamburguesa)
# ------------------------------------------------
class Hamburguesa:
    """
    Representa la hamburguesa final que se arma paso por paso.
    """
    def __init__(self):
        self.pan = None
        self.carne = None
        self.queso = None
        self.extras = []

    def __str__(self):
        return (
            f"Hamburguesa: [Pan: {self.pan}, Carne: {self.carne}, "
            f"Queso: {self.queso}, Extras: {self.extras}]"
        )


# ------------------------------------------------
# 2. Builder (Interfaz de construcción)
# ------------------------------------------------
class HamburguesaBuilder(ABC):
    """
    Define los pasos para armar una hamburguesa.
    """

    @property
    @abstractmethod
    def producto(self) -> Hamburguesa:
        pass

    @abstractmethod
    def reset(self):
        pass

    @abstractmethod
    def agregar_pan(self):
        pass

    @abstractmethod
    def agregar_carne(self):
        pass

    @abstractmethod
    def agregar_queso(self):
        pass

    @abstractmethod
    def agregar_extras(self):
        pass


# ------------------------------------------------
# 3. Concrete Builder (Constructor Específico)
# ------------------------------------------------
class HamburguesaGourmetBuilder(HamburguesaBuilder):
    """
    Implementación de un constructor que crea hamburguesas gourmet.
    """

    def __init__(self):
        self.reset()

    def reset(self):
        self._hamburguesa = Hamburguesa()

    @property
    def producto(self) -> Hamburguesa:
        terminada = self._hamburguesa
        self.reset()
        return terminada

    def agregar_pan(self):
        self._hamburguesa.pan = "Pan brioche tostado"

    def agregar_carne(self):
        self._hamburguesa.carne = "Carne Angus 150g"

    def agregar_queso(self):
        self._hamburguesa.queso = "Queso cheddar madurado"

    def agregar_extras(self):
        self._hamburguesa.extras = ["Tocino caramelizado", "Cebolla crispy", "Salsa de la casa"]


# ------------------------------------------------
# 4. Director (Define la receta)
# ------------------------------------------------
class Chef:
    """
    El chef sabe en qué orden preparar distintos tipos de hamburguesas.
    """

    def __init__(self):
        self._builder = None

    @property
    def builder(self) -> HamburguesaBuilder:
        return self._builder

    @builder.setter
    def builder(self, builder: HamburguesaBuilder):
        self._builder = builder

    def preparar_gourmet_completa(self):
        self.builder.agregar_pan()
        self.builder.agregar_carne()
        self.builder.agregar_queso()
        self.builder.agregar_extras()

    def preparar_simple(self):
        self.builder.agregar_pan()
        self.builder.agregar_carne()


# ------------------------------------------------
# 5. Código Cliente
# ------------------------------------------------

chef = Chef()
builder_gourmet = HamburguesaGourmetBuilder()

print("Cliente: Quiero una hamburguesa gourmet completa.")
chef.builder = builder_gourmet
chef.preparar_gourmet_completa()
hamburguesa1 = builder_gourmet.producto
print(hamburguesa1)

print("\nCliente: Quiero una hamburguesa simple (sin Chef).")
builder_gourmet.agregar_pan()
builder_gourmet.agregar_carne()
print(builder_gourmet.producto)
