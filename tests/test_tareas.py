import unittest
from tareas import agregar, filtrar_por_prioridad, pendientes


class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")


class TestPrioridad(unittest.TestCase):
    def test_prioridad_por_defecto_media(self):
        self.assertEqual(agregar([], "Leer")["prioridad"], "media")

    def test_prioridades_validas(self):
        tareas = []
        for p in ("alta", "media", "baja", "urgente"):  # PASO 31: cambio temporal, exige prioridad no definida
            self.assertEqual(agregar(tareas, f"Tarea {p}", p)["prioridad"], p)

    def test_prioridad_invalida_lanza_value_error_y_no_agrega(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Leer", "urgente")
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B", "baja")
        agregar(tareas, "C", "alta")
        self.assertEqual([t["titulo"] for t in filtrar_por_prioridad(tareas, "alta")], ["A", "C"])
        self.assertEqual(filtrar_por_prioridad(tareas, "media"), [])

    def test_filtrar_con_prioridad_invalida_lanza_value_error(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")

    def test_regresion_pendientes_devuelve_copia_de_todas(self):
        tareas = []
        agregar(tareas, "A")
        agregar(tareas, "B", "alta")
        resultado = pendientes(tareas)
        self.assertEqual(resultado, tareas)
        self.assertIsNot(resultado, tareas)


if __name__ == "__main__":
    unittest.main()
