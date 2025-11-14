# Integrantes

**Jonatan Rios Allin**
**Fredy Alejandro Diaz Sarmiento**

# Resumen de Patrones de Diseño en Python

---

## 1. Factory Method (Método de Fábrica)

* **Ejemplo (Videojuego – Enemigos):**
  El código define una clase abstracta `FábricaEnemigos`, la cual declara el método `crear_enemigo()`.
  Las clases concretas (`FábricaOrco`, `FábricaDragon`, `FábricaRobot`) implementan ese método para devolver un tipo específico de enemigo.
  El método `invocar()` del creador funciona sin saber qué enemigo está creando: solo llama a `crear_enemigo()` y ejecuta su ataque.
  Esto permite añadir nuevos enemigos sin modificar el código del cliente.

---

## 2. Builder (Constructor)

* **Ejemplo (Hamburguesas Gourmet):**
  El patrón se aplica construyendo una `Hamburguesa` paso por paso.
  El `HamburguesaGourmetBuilder` sabe cómo agregar pan, carne, queso y extras.
  El `Chef` actúa como Director y define diferentes recetas (`preparar_gourmet_completa()` y `preparar_simple()`).
  El cliente puede usar el Director o construir una hamburguesa personalizada sin él.

---

## 3. Prototype (Prototipo)

* **Ejemplo (Personajes RPG):**
  La clase `Personaje` implementa el método `clonar()`, que usa `copy.deepcopy()` para duplicar completamente un personaje sin compartir referencias internas.
  Partiendo de un prototipo inicial (“Guerrero nivel 1”), se generan clones iguales o modificados (por ejemplo, subir nivel o agregar habilidades) sin alterar el prototipo original.

---

## 4. Decorator (Decorador)

* **Ejemplo (Armas y Mejoras):**
  El código empieza con un arma base (`PistolaBase`) y luego se aplican mejoras envolviendo el objeto:
  `arma = MiraLaser(arma)`, `arma = Supresor(arma)`, etc.
  Cada decorador aumenta el daño y extiende la descripción del arma sin modificar su estructura interna.
  Esto permite crear combinaciones dinámicas como:
  **"Pistola estándar + Mira Láser + Supresor + Munición Explosiva"**.

---

## 5. Adapter (Adaptador)

* **Ejemplo (Sensor CSV → Sistema Moderno):**
  El sensor antiguo (`SensorLegacyCSV`) devuelve datos en formato CSV, que el sistema moderno no acepta.
  El `AdaptadorSensorCSV` actúa como intermediario: recibe la cadena CSV, la interpreta y entrega un diccionario con los datos.
  El cliente (`cliente_lectura`) solo interactúa con la interfaz moderna (`InterfazSensorModerno`) sin saber que los datos vienen de un componente obsoleto.

---