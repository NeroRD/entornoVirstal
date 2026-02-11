"""
Sistema de gestion de tareas (To-Do Manager)

Autor: Marcos Vasquez Diaz
Date: 2026-07-02
"""

import json
from datetime import datetime

# Contantes
ARCHIVO_TAREAS = "tareas.json"
FORMATO_FECHA = "%Y-%m-%d %H:%M:%S"

class Tarea:
    """
    Representa una tarea individual con un título, descripción, fecha de creación y estado de completada.
    
    Attributes:
        titulo (str): El título de la tarea.
        completada (bool): Indica si la tarea ha sido completada o no.
        fecha_creacion (datetime): La fecha y hora en que se creó la tarea.
    """
    def __init__(self, titulo):
        """Inicializa una nueva tarea."""
        self.titulo = titulo
        self.completada = False
        self.fecha_creacion = datetime.now()
        


    def marcar_completada(self):
        """Marca la tarea como completada."""
        self.completada = True

    def to_dict(self):
        """Convierte la tare a un diccionario para su almacenamiento en JSON."""

        return {
            "titulo": self.titulo,
            "completada": self.completada,
            "fecha_creacion": self.fecha_creacion.strftime(FORMATO_FECHA)
            }
    @classmethod
    def from_dict(cls, data):
        """
        Docstring for from_dict
        
        :param cls: Description
        :param data: Description
        
        
        Crea una instancia de Tarea desde un diccionario.
        
        args:
        data(dict): Diccionario con los datos de la Tarea
        
        return:
        Tarea: Nueva instancia de Tarea.
        """
    
        tarea = cls(data["titulo"])
        tarea.completada = data["completada"]
        tarea.fecha_creacion = datetime.strptime(data["fecha_creacion"], FORMATO_FECHA)
        return tarea
    

    def __str__(self):
        """Replesentacion en cadena de la tarea."""
        estado = "✅" if self.completada else "⏳"
        return f"{estado} {self.titulo}"



class GestorTareas:
    """Gestiona la coleccion de tareas."""
    

    def __init__(self):
        """Inicializa el Gestor de Tareas."""
        self.tareas = []
        self.cargar_tareas()

    def agregar_tarea(self, titulo):
        """
        Agrega una nueva tarea a la lista.

        Args:
            titulo (str): Titulo de la nueva Tarea.
        """
        if not titulo.strip():
            raise ValueError("El titulo no puede estar vacio")
        nueva_tarea = Tarea(titulo.strip())
        self.tareas.append(nueva_tarea)
        self.guardar_tareas()
        
        
    def listar_tareas(self):
        """Muestra todas las tareas."""
        if not self.tareas:
            print("No hay tareas registradas.")
            return
        
        print("\nLista de tareas:")
        for i, tarea in enumerate(self.tareas, 1):
            print(f"{i}. {tarea}")

    def marcar_completada(self, indice):
        """
        Marca una tarea como completada.


        Args:
            indice(init): Indice de la tarea ( 1-based).
        
        
        Returns:
            bool: True si se marco correctamente, False si el indice es invalido.
        """  
        
        if 1 <= indice <= len(self.tareas):
            self.tareas[indice - 1].marcar_completada()
            self.guardar_tareas()
        return False
    

    def eliminar_tarea(self, indice):
        """
        Elimina una tarea de la lista.

        Args:
            indice(int): Indice de la tarea (1-based).
        
        Returns:
            bool: True si se elimino correctamente, False si el indice es invalido.
        """
        if 1 <= indice <= len(self.tareas):
            del self.tareas[indice - 1]
            self.guardar_tareas()
            return True
        return False
    


    def guardar_tareas(self):
        """Guarda las tareas en un archivo JSON."""
        with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as f:
            json.dump([tarea.to_dict() for tarea in self.tareas], f, ensure_ascii=False, indent=2)
    


    def cargar_tareas(self):
        """ Carga las tareas desde un archivo JSON."""
        try:
            with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as f:
                datos = json.load(f)
                self.tareas = [Tarea.from_dict(item) for item in datos]
        except FileNotFoundError:
                # Si el archivo no existe, creamos uno vacio
                self.guardar_tareas()
        except(json.JSONDecodeError, KeyError, TypeError) as e:
            print(f"Error al cargar las tareas: {e}. Se creara un archivo nuevo.")
            self.tareas = []
            self.guardar_tareas()






    