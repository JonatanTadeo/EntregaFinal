from abc import ABC, abstractmethod

# ------------------------------------------------
# 1. Componente (Interfaz común)
# ------------------------------------------------
class Arma(ABC):
    @abstractmethod
    def dano(self) -> float:
        pass

    @abstractmethod
    def descripcion(self) -> str:
        pass


# ------------------------------------------------
# 2. Componente Concreto (Arma base)
# ------------------------------------------------
class PistolaBase(Arma):
    def dano(self) -> float:
        return 10.0  # Daño base de una pistola

    def descripcion(self) -> str:
        return "Pistola estándar"


# ------------------------------------------------
# 3. Decorador Base
# ------------------------------------------------
class MejoraArma(Arma):
    def __init__(self, arma: Arma):
        self._arma = arma

    def dano(self) -> float:
        return self._arma.dano()

    def descripcion(self) -> str:
        return self._arma.descripcion()


# ------------------------------------------------
# 4. Decoradores Concretos (Mejoras del arma)
# ------------------------------------------------

class MiraLaser(MejoraArma):
    def dano(self) -> float:
        return self._arma.dano() + 2.0  # Aumenta precisión → más daño

    def descripcion(self) -> str:
        return f"{self._arma.descripcion()} + Mira Láser"


class Supresor(MejoraArma):
    def dano(self) -> float:
        return self._arma.dano() + 1.5  # Ligero aumento por estabilidad

    def descripcion(self) -> str:
        return f"{self._arma.descripcion()} + Supresor"


class MunicionExplosiva(MejoraArma):
    def dano(self) -> float:
        return self._arma.dano() + 8.0  # Aumenta daño explosivo

    def descripcion(self) -> str:
        return f"{self._arma.descripcion()} + Munición Explosiva"


# ------------------------------------------------
# Código Cliente
# ------------------------------------------------

arma = PistolaBase()
print(f"Arma: {arma.descripcion()} | Daño: {arma.dano()}")

arma = MiraLaser(arma)
print(f"Arma: {arma.descripcion()} | Daño: {arma.dano()}")

arma = Supresor(arma)
print(f"Arma: {arma.descripcion()} | Daño: {arma.dano()}")

arma = MunicionExplosiva(arma)
print(f"Arma final: {arma.descripcion()} | Daño total: {arma.dano()}")
