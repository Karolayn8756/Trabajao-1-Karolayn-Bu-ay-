# Ejemplo de un sistema de archivos distribuido simple con registro (log)
import datetime  # Para registrar fecha y hora en cada acción

# Función para escribir en el archivo de logs
def registrar_log(mensaje):
    # Obtener fecha y hora actual
    hora_actual = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Guardar el mensaje en el archivo de texto
    with open("registro_logs.txt", "a") as archivo_log:
        archivo_log.write(f"[{hora_actual}] {mensaje}\n")
    # Mostrar también en pantalla
    print(mensaje)


# Clase Nodo
class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.archivos = {}

    def almacenar_archivo(self, nombre_archivo, contenido):
        # Guardar el archivo en el nodo
        self.archivos[nombre_archivo] = contenido
        # Registrar el movimiento
        registrar_log(f"Se almacenó '{nombre_archivo}' en el nodo {self.nombre}")

    def obtener_archivo(self, nombre_archivo):
        # Registrar la búsqueda
        registrar_log(f"Buscando '{nombre_archivo}' en el nodo {self.nombre}...")
        # Devolver el archivo si existe
        return self.archivos.get(nombre_archivo, None)


# Crear nodos
nodo_a = Nodo("A")
nodo_b = Nodo("B")
nodo_c = Nodo("C")

# Almacenar archivos en nodos
nodo_a.almacenar_archivo("archivo1.txt", "Contenido del archivo 1")
nodo_b.almacenar_archivo("archivo2.txt", "Contenido del archivo 2")
nodo_c.almacenar_archivo("archivo3.txt", "Contenido del archivo 3")

# Función para obtener un archivo desde cualquier nodo
def obtener_archivo_distribuido(nombre_archivo):
    for nodo in [nodo_a, nodo_b, nodo_c]:
        contenido = nodo.obtener_archivo(nombre_archivo)
        if contenido:
            registrar_log(f"Archivo '{nombre_archivo}' encontrado en el nodo {nodo.nombre}")
            return contenido
    registrar_log(f"Archivo '{nombre_archivo}' no encontrado en ningún nodo")
    return "Archivo no encontrado"


# Probar la búsqueda de un archivo
registrar_log("--- Intentando recuperar un archivo ---")
print(obtener_archivo_distribuido("archivo2.txt"))






# 🧩 1. Múltiples nodos que cooperan

# Cada objeto de la clase Nodo representa una máquina independiente dentro del sistema distribuido.
# En un entorno real, esos nodos podrían ser:

# Computadoras diferentes conectadas por una red.

# Servidores que almacenan partes del sistema de archivos.

# En el programa, se crean tres nodos:

# nodo_a = Nodo("A")
# nodo_b = Nodo("B")
# nodo_c = Nodo("C")


# Esto simula una red de tres nodos que trabajan de forma conjunta.

# 🗂️ 2. Distribución de datos

# Cada nodo almacena una parte del conjunto total de archivos:

# nodo_a.almacenar_archivo("archivo1.txt", "Contenido del archivo 1")
# nodo_b.almacenar_archivo("archivo2.txt", "Contenido del archivo 2")
# nodo_c.almacenar_archivo("archivo3.txt", "Contenido del archivo 3")


# 👉 Esto representa la distribución de recursos o datos entre varios nodos, un principio básico en los sistemas distribuidos.

# 🔄 3. Cooperación para ofrecer un servicio común

# La función:

# def obtener_archivo_distribuido(nombre_archivo):
#     for nodo in [nodo_a, nodo_b, nodo_c]:
#         contenido = nodo.obtener_archivo(nombre_archivo)
#         if contenido:
#             return contenido


# recorre todos los nodos para encontrar el archivo solicitado.
# Es decir, el sistema completo (todos los nodos) coopera para ofrecer un servicio común: el acceso a archivos.

# Esto es exactamente lo que hacen sistemas distribuidos reales como HDFS (Hadoop Distributed File System) o Google File System (GFS).

# 🌐 4. Transparencia de acceso

# Desde la perspectiva del usuario, no importa en qué nodo está almacenado el archivo.
# El usuario simplemente llama a obtener_archivo_distribuido("archivo2.txt") y el sistema se encarga de buscarlo.

# Eso ilustra el principio de transparencia de ubicación, característico de los sistemas distribuidos.

# ⚙️ 5. Abstracción del entorno distribuido

# Aunque en este ejemplo todo ocurre dentro de un mismo programa (sin red real), el modelo lógico es el mismo:

# Nodos independientes

# Recursos distribuidos

# Coordinación y comunicación

# Servicio compartido

# Por eso se considera un ejemplo conceptual o didáctico de sistema distribuido.

# 🧠 En resumen
# Elemento	Representación en el código
# Nodos	Objetos Nodo
# Distribución	Archivos repartidos entre nodos
# Comunicación	Iteración y consultas entre nodos
# Transparencia	El usuario no sabe en qué nodo está el archivo
# Servicio común	Búsqueda y recuperación de archivos