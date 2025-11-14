from abc import ABC, abstractmethod

# ------------------------------------------------
# PRODUCTO
# ------------------------------------------------
class Enemigo(ABC):
    @abstractmethod
    def atacar(self):
        pass


class Orco(Enemigo):
    def atacar(self):
        print("Orco ataca con su hacha brutalmente!")


class Dragon(Enemigo):
    def atacar(self):
        print("Dragón lanza una llamarada devastadora!")


class Robot(Enemigo):
    def atacar(self):
        print("Robot dispara ráfagas de energía láser!")


# ------------------------------------------------
# CREADOR
# ------------------------------------------------
class FábricaEnemigos(ABC):
    @abstractmethod
    def crear_enemigo(self) -> Enemigo:
        pass

    def invocar(self):
        enemigo = self.crear_enemigo()
        enemigo.atacar()


# ------------------------------------------------
# CREADORES CONCRETOS
# ------------------------------------------------
class FábricaOrco(FábricaEnemigos):
    def crear_enemigo(self) -> Enemigo:
        return Orco()


class FábricaDragon(FábricaEnemigos):
    def crear_enemigo(self) -> Enemigo:
        return Dragon()


class FábricaRobot(FábricaEnemigos):
    def crear_enemigo(self) -> Enemigo:
        return Robot()


# ------------------------------------------------
# CLIENTE
# ------------------------------------------------

print("Invocando enemigo tipo ORCO:")
factory = FábricaOrco()
factory.invocar()

print("\nInvocando enemigo tipo DRAGÓN:")
factory = FábricaDragon()
factory.invocar()

print("\nInvocando enemigo tipo ROBOT:")
factory = FábricaRobot()
factory.invocar()
