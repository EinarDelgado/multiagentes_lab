Para cumplir con el requisito MCP, necesitamos agregar una nueva funcionalidad de prioridad a la tarea y ajustar las funciones existentes para trabajar con esa. Aquí tienes el código con los cambios necesarios, junto con pruebas válidas, inválidas y de regresión.

```python
def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError(f"Prioridad {prioridad} no válida")
    
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea


def pendientes(tareas):
    return list(tareas)


def filtrar_por_prioridad(tareas, prioridad):
    return [tarea for tarea in tareas if tarea["prioridad"] == prioridad]


# Pruebas válidas
tareas = []
agregar(tareas, "Comprar leche", "baja")
agregar(tareas, "Estudiar inglés", "media")
agregar(tareas, "Ir a la reunión", "alta")

# Pruebas inválidas
try:
    agregar(tareas, "", "media")
except ValueError as e:
    print(e)  # Debería imprimir "Título obligatorio"

try:
    agregar(tareas, "Comprar leche", "alta-baja")
except ValueError as e:
    print(e)  # Debería imprimir "Prioridad alta-baja no válida"

# Pruebas de regresión
# Revisar si el prioridad se guarda correctamente
assert len(tareas) == 3
assert tareas[0]["prioridad"] == "baja"
assert tareas[1]["prioridad"] == "media"
assert tareas[2]["prioridad"] == "alta"

# Pruebas de filtrado
filtradas = filtrar_por_prioridad(tareas, "baja")
assert filtradas == [tareas[0]]

filtradas = filtrar_por_prioridad(tareas, "media")
assert filtradas == [tareas[1]]

filtradas = filtrar_por_prioridad(tareas, "alta")
assert filtradas == [tareas[2]]

filtradas = filtrar_por_prioridad(tareas, "otra")
assert filtradas == []

print("Todas las pruebas se han completado correctamente.")
```

### Explicación:

1. **Agregar Prioridad**:
   - Agregamos un tercer parámetro `prioridad` a la función `agregar`, con valor por defecto `"media"`.
   - Validamos que la prioridad sea una de las opciones válidas (`"alta"`, `"media"`, `"baja"`).

2. **Filtrar Por Prioridad**:
   - Creamos una función `filtrar_por_prioridad` que filtra las tareas según la prioridad especificada.

3. **Pruebas**:
   - **Pruebas válidas**: Verificamos que se pueda agregar tareas con diferentes prioridades y que el prioridad se guarda correctamente.
   - **Pruebas inválidas**: Verificamos que se lance un `ValueError` cuando se intenta agregar tareas con prioridades inválidas.
   - **Pruebas de regresión**: Verificamos que la prioridad se guarda correctamente y que la función `filtrar_por_prioridad` funciona correctamente.

Este código cumple con los requisitos proporcionados.