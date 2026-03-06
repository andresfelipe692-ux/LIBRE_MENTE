# Proyecto: Libre Mente
# Programa interactivo en Python para prevenir adicciones juveniles
# Con base de datos SQLite
#esto es un cambio de prueba en la rama feature


import sqlite3
import os

class DatabaseManager:
    """
    Gestiona todas las interacciones con la base de datos SQLite.
    Encapsula la conexión, creación de tablas y operaciones CRUD.
    """
    def __init__(self, db_name="libre_mente.db"):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self._connect()
        self._create_table()

    def _connect(self):
        """Establece la conexión con la base de datos."""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.cursor = self.conn.cursor()
        except sqlite3.Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            # Considerar una estrategia de reintento o terminar el programa

    def _create_table(self):
        """Crea la tabla de actividades si no existe."""
        if self.cursor:
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS actividades (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    tipo TEXT,
                    descripcion TEXT,
                    ubicacion TEXT,
                    horarios TEXT,
                    contacto TEXT
                )
            ''')
            self.conn.commit()
        else:
            print("No se pudo crear la tabla, la conexión a la DB no está establecida.")

    def close(self):
        """Cierra la conexión con la base de datos."""
        if self.conn:
            self.conn.close()
            self.conn = None
            self.cursor = None

    def add_activity(self, nombre, tipo, descripcion, ubicacion, horarios, contacto):
        """Inserta una nueva actividad en la base de datos."""
        try:
            self.cursor.execute(
                "INSERT INTO actividades (nombre, tipo, descripcion, ubicacion, horarios, contacto) VALUES (?, ?, ?, ?, ?, ?)",
                (nombre, tipo, descripcion, ubicacion, horarios, contacto)
            )
            self.conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error al agregar actividad: {e}")
            return False

    def search_activities(self, filter_by, value):
        """
        Busca actividades por un filtro (tipo o ubicacion) y un valor.
        Retorna una lista de tuplas con los resultados.
        """
        try:
            # Validación simple para evitar inyección SQL básica en el nombre de la columna
            if filter_by not in ['tipo', 'ubicacion']:
                print("Filtro inválido. Use 'tipo' o 'ubicacion'.")
                return []

            self.cursor.execute(f"SELECT * FROM actividades WHERE {filter_by} LIKE ?", (f"%{value}%",))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error al buscar actividades: {e}")
            return []

    def get_recommendations(self, interes):
        """
        Obtiene actividades recomendadas basadas en un interés (tipo).
        Retorna una lista de tuplas con los resultados.
        """
        try:
            self.cursor.execute("SELECT * FROM actividades WHERE tipo LIKE ?", (f"%{interes}%",))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error al obtener recomendaciones: {e}")
            return []

def agregar_actividad_interactivo(db_manager):
    """Función interactiva para que el usuario agregue una actividad."""
    print("\n--- Agregar Nueva Actividad ---")
    nombre = input("Nombre de la actividad: ")
    tipo = input("Tipo (deporte, arte, tecnología, voluntariado, etc.): ")
    descripcion = input("Descripción breve: ")
    ubicacion = input("Ubicación: ")
    horarios = input("Horarios: ")
    contacto = input("Contacto: ")

    if db_manager.add_activity(nombre, tipo, descripcion, ubicacion, horarios, contacto):
        print("Actividad agregada exitosamente.\n")
    else:
        print("Fallo al agregar la actividad. Por favor, intente de nuevo.\n")

def buscar_actividades_interactivo(db_manager):
    """Función interactiva para que el usuario busque actividades."""
    print("\n--- Buscar Actividades ---")
    filtro = input("Filtrar por (tipo/ubicacion): ").lower()
    valor = input(f"Ingrese el valor para {filtro}: ")

    resultados = db_manager.search_activities(filtro, valor)

    if resultados:
        for act in resultados:
            print(f"\nActividad: {act[1]}\nTipo: {act[2]}\nDescripción: {act[3]}\nUbicación: {act[4]}\nHorarios: {act[5]}\nContacto: {act[6]}\n")
    else:
        print("No se encontraron actividades con ese filtro.\n")

def recomendaciones_interactivo(db_manager):
    """Función interactiva para mostrar recomendaciones."""
    print("\n--- Recomendaciones Personalizadas ---")
    interes = input("¿Qué te gusta? (arte, deporte, ciencia, voluntariado...): ").lower()

    actividades = db_manager.get_recommendations(interes)

    if actividades:
        print("\nTe recomendamos estas actividades:")
        for act in actividades:
            print(f"- {act[1]} ({act[2]}) - {act[4]}")
    else:
        print("No encontramos actividades con ese interés, pero puedes explorar otras.\n")

def consejos():
    """Muestra consejos para una vida saludable."""
    print("\n--- Consejos para una Vida Saludable ---")
    tips = [
        "Rodéate de personas que te apoyen y te inspiren.",
        "Busca actividades que te apasionen y te reten.",
        "Habla con alguien de confianza si te sientes presionado.",
        "Recuerda que tus decisiones construyen tu futuro.",
        "Tener un propósito claro te aleja de caminos riesgosos."
    ]
    for tip in tips:
        input("Presiona Enter para ver un consejo...")
        print(f"\n💡 {tip}\n")

def testimonios():
    """Muestra testimonios breves de jóvenes."""
    print("\n--- Testimonios de Jóvenes ---")
    historias = [
        "'Antes pasaba mucho tiempo sin hacer nada, pero el teatro me dio una voz.' - Laura, 16 años",
        "'Descubrí el fútbol comunitario y ahora soy capitán de mi equipo.' - Andrés, 15 años",
        "'Un taller de robótica me mostró que podía construir cosas increíbles.' - Mariana, 17 años"
    ]
    for h in historias:
        print(f"📢 {h}\n")

def menu():
    """Función principal del menú del programa."""
    # Inicializa el gestor de la base de datos
    db_manager = DatabaseManager()

    while True:
        print("""
======== LIBRE MENTE ========
1. Buscar actividades
2. Recomendaciones según mis intereses
3. Agregar nueva actividad (admin)
4. Consejos interactivos
5. Escuchar testimonios
6. Salir
=============================
""")
        opcion = input("Selecciona una opción (1-6): ")

        if opcion == "1":
            buscar_actividades_interactivo(db_manager)
        elif opcion == "2":
            recomendaciones_interactivo(db_manager)
        elif opcion == "3":
            agregar_actividad_interactivo(db_manager)
        elif opcion == "4":
            consejos()
        elif opcion == "5":
            testimonios()
        elif opcion == "6":
            print("Gracias por usar Libre Mente. ¡Hasta pronto!")
            db_manager.close() # Asegura que la conexión a la DB se cierre al salir
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

# Punto de entrada principal del programa
if __name__ == "__main__":
    menu()


