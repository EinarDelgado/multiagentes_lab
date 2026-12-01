### tareas.py

```python
def agregar(tareas, titulo):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": "media"}
    tareas.append(tarea)
    return tarea


def pendientes(tareas):
    return list(tareas)


def filtrar_por_prioridad(tareas, prioridad):
    return [tarea for tarea in tareas if tarea.get("prioridad") == prioridad]
```

### tests/test_tareas.py

```python
import unittest

class TestTareas(unittest.TestCase):

    def test_agregar_tarea_no_vacia(self):
        tareas = []
        tarea = agregar(tareas, "Comprar leche")
        self.assertEqual(tarea, {"id": 1, "titulo": "Comprar leche", "prioridad": "media"})
        self.assertEqual(len(tareas), 1)

    def test_agregar_tarea_vacia(self):
        tareas = []
        with self.assertRaises(ValueError) as context:
            agregar(tareas, "")
        self.assertEqual(str(context.exception), "Título obligatorio")

    def test_agregar_tarea_vacia_despues_de_tarea(self):
        tareas = [{"id": 1, "titulo": "Lavar la ropa"}]
        with self.assertRaises(ValueError) as context:
            agregar(tareas, "")
        self.assertEqual(str(context.exception), "Título obligatorio")

    def test_pendientes_devuelve_todas_las_tareas(self):
        tareas = [{"id": 1, "titulo": "Comprar leche"}, {"id": 2, "titulo": "Lavar la ropa"}]
        pendientes = pendientes(tareas)
        self.assertEqual(pendientes, [{"id": 1, "titulo": "Comprar leche", "prioridad": "media"}, {"id": 2, "titulo": "Lavar la ropa", "prioridad": "media"}])

    def test_pendientes_devuelve_lista_vacia_si_no_hay_tareas(self):
        tareas = []
        pendientes = pendientes(tareas)
        self.assertEqual(pendientes, [])

    def test_filtrar_por_prioridad(self):
        tareas = [
            {"id": 1, "titulo": "Tarea 1", "prioridad": "alta"},
            {"id": 2, "titulo": "Tarea 2", "prioridad": "media"},
            {"id": 3, "titulo": "Tarea 3", "prioridad": "baja"},
        ]
        tareas_alta = filtrar_por_prioridad(tareas, "alta")
        tareas_media = filtrar_por_prioridad(tareas, "media")
        tareas_baja = filtrar_por_prioridad(tareas, "baja")

        self.assertEqual(tareas_alta, [{"id": 1, "titulo": "Tarea 1", "prioridad": "alta"}])
        self.assertEqual(tareas_media, [{"id": 2, "titulo": "Tarea 2", "prioridad": "media"}])
        self.assertEqual(tareas_baja, [{"id": 3, "titulo": "Tarea 3", "prioridad": "baja"}])

        # Prueba con prioridad no encontrada
        tareas_nueva_prioridad = filtrar_por_prioridad(tareas, "nueva_prioridad")
        self.assertEqual(tareas_nueva_prioridad, [])

        # Prueba con prioridad vacía
        tareas_prioridad_vacia = filtrar_por_prioridad(tareas, "")
        self.assertEqual(tareas_prioridad_vacia, [])

if __name__ == '__main__':
    unittest.main()
```

Este código incluye dos bloques de código:

1. `tareas.py`: Define las funciones `agregar`, `pendientes` y `filtrar_por_prioridad` según los requisitos especificados.
2. `tests/test_tareas.py`: Escriben tests unitarios utilizando `unittest` para verificar la funcionalidad de las funciones de `tareas.py`. Los tests incluyen pruebas válidas, inválidas y de regresión para garantizar que la API cumple con los criterios de aceptación.