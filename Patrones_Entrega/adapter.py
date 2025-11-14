from abc import ABC, abstractmethod

# ------------------------------------------------
# 1. Adaptee (Sistema viejo que usa CSV)
# ------------------------------------------------
class SensorLegacyCSV:
    """
    Este es el sensor antiguo. Funciona bien, pero entrega la
    información en formato CSV, que nuestro sistema moderno no usa.
    """
    def obtener_datos_csv(self) -> str:
        # Simulación de respuesta en CSV
        # formato: "temperatura,unidad"
        return "23.7,Celsius"


# ------------------------------------------------
# 2. Target (Interfaz moderna que el cliente espera)
# ------------------------------------------------
class InterfazSensorModerno(ABC):
    """
    El cliente moderno solo entiende este método.
    Debe recibir un diccionario con los datos.
    """
    @abstractmethod
    def obtener_datos(self) -> dict:
        pass


# ------------------------------------------------
# 3. Adapter (Traduce de CSV a Dict)
# ------------------------------------------------
class AdaptadorSensorCSV(InterfazSensorModerno):
    """
    El adaptador se encarga de recibir datos del sensor viejo
    en CSV y convertirlos en un diccionario comprensible.
    """
    def __init__(self, sensor_viejo: SensorLegacyCSV):
        self.sensor_viejo = sensor_viejo

    def obtener_datos(self) -> dict:
        csv_raw = self.sensor_viejo.obtener_datos_csv()
        print("Adaptador: Convirtiendo CSV → Diccionario...")

        # Parsea el CSV (simple)
        temperatura, unidad = csv_raw.split(",")

        datos = {
            "temperatura": float(temperatura),
            "unidad": unidad
        }

        return datos


# ------------------------------------------------
# 4. Cliente
# ------------------------------------------------
def cliente_lectura(sensor_moderno: InterfazSensorModerno):
    """
    El cliente desconoce completamente el CSV.
    Solo usa la interfaz moderna.
    """
    print("\nCliente: Solicitando medición del sensor...")
    datos = sensor_moderno.obtener_datos()
    print(f"Cliente: Datos recibidos → {datos}")


# ------------------------------------------------
# Ejecución del programa
# ------------------------------------------------
print("--- Ejecutando Sistema con Adaptador de Sensor ---")

# 1. Crear sensor viejo
sensor_viejo = SensorLegacyCSV()

# 2. Adaptarlo
adaptador = AdaptadorSensorCSV(sensor_viejo)

# 3. Consumirlo con el cliente
cliente_lectura(adaptador)
