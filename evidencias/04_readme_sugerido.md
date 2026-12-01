# README.md

## Propósito

Este módulo proporciona una funcionalidad básica de gestión de tareas. Ofrece dos funciones principales: `agregar` y `pendientes`.

## Funciones Públicas

### `agregar(tareas, titulo, prioridad="media")`

**Propósito**: Agrega una nueva tarea a la lista de tareas.

**Entrada**:
- `tareas`: Una lista de tareas existentes.
- `titulo`: Una cadena que representa el título de la nueva tarea.
- `prioridad` (opcional): Una cadena que representa la prioridad de la tarea. Los valores válidos son "alta", "media" y "baja". Por defecto, es "media".

**Salida**: Un diccionario que representa la tarea recién agregada.

**Códigos de Error**:
- Si `titulo` está vacío, se lanza un `ValueError` con el mensaje "Título obligatorio".

### `pendientes(tareas)`

**Propósito**: Devuelve una lista de todas las tareas pendientes de la lista de tareas.

**Entrada**: Una lista de tareas existentes.

**Salida**: Una lista de tareas pendientes.

## Criterios de Aceptación Verificables

1. **Criterio 1**: `agregar(tareas, titulo)` debe agregar una tarea con un `id` único y un `titulo` no vacío a la lista `tareas`.
2. **Criterio 2**: `agregar(tareas, titulo)` debe devolver una tarea con un `id` único y un `titulo` no vacío si se agrega correctamente.
3. **Criterio 3**: `agregar(tareas, titulo)` debe lanzar un `ValueError` si `titulo` está vacío.
4. **Criterio 4**: `pendientes(tareas)` debe devolver una lista que contiene todas las tareas en la lista `tareas`, incluyendo las pendientes.

## Lista de Pruebas Unitarias a Escribir

1. **Prueba 1: Agregar tarea con un título no vacío**
   - **Entrada**: `tareas = []`, `titulo = "Comprar leche"`
   - **Verificación**: Tarea debe tener un `id` de 1, `titulo` igual a "Comprar leche" y debe estar en `tareas`.

2. **Prueba 2: Agregar tarea con un título vacío**
   - **Entrada**: `tareas = []`, `titulo = ""`
   - **Verificación**: Debe lanzar un `ValueError` con el mensaje "Título obligatorio".

3. **Prueba 3: Agregar tarea con un título vacío después de otra tarea**
   - **Entrada**: `tareas = [{"id": 1, "titulo": "Lavar la ropa"}]`, `titulo = ""`
   - **Verificación**: Debe lanzar un `ValueError` con el mensaje "Título obligatorio".

4. **Prueba 4: Pendientes debe devolver todas las tareas**
   - **Entrada**: `tareas = [{"id": 1, "titulo": "Comprar leche"}, {"id": 2, "titulo": "Lavar la ropa"}]`
   - **Verificación**: `pendientes(tareas)` debe devolver una lista que contenga las dos tareas.

5. **Prueba 5: Pendientes debe devolver una lista vacía si no hay tareas**
   - **Entrada**: `tareas = []`
   - **Verificación**: `pendientes(tareas)` debe devolver una lista vacía.

## Ejecución de Pruebas

Para ejecutar las pruebas unitarias, use el siguiente comando:

```bash
python -m unittest discover -s tests -v
```

Este comando busca y ejecuta todas las pruebas en la carpeta `tests` que se especifica, mostrando el resultado detallado de cada prueba.