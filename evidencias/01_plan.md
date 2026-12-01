### 1) Contrato de API

#### Función `agregar(tareas, titulo)`

**Entrada**:
- `tareas`: Una lista de tareas, donde cada tarea es un diccionario con los campos `id` y `titulo`.
- `titulo`: Una cadena que representa el título de la nueva tarea.

**Salida**:
- Un diccionario que representa la tarea recién agregada, con el campo `id` y `titulo`.

**Códigos de Error**:
- Si `titulo` está vacío, se lanza un `ValueError` con el mensaje "Título obligatorio".

#### Función `pendientes(tareas)`

**Entrada**:
- `tareas`: La lista de tareas.

**Salida**:
- Una lista de tareas que se encuentran en estado pendiente. En este caso, se devuelven todas las tareas en su estado actual.

**Códigos de Error**:
- Nada en particular, ya que devuelve todos los elementos de la lista.

### 2) Criterios de aceptación verificables

1. **Criterio 1**: `agregar(tareas, titulo)` debe agregar una tarea con un `id` único y un `titulo` no vacío a la lista `tareas`.
2. **Criterio 2**: `agregar(tareas, titulo)` debe devolver una tarea con un `id` único y un `titulo` no vacío si se agrega correctamente.
3. **Criterio 3**: `agregar(tareas, titulo)` debe lanzar un `ValueError` si `titulo` está vacío.
4. **Criterio 4**: `pendientes(tareas)` debe devolver una lista que contiene todas las tareas en la lista `tareas`, incluyendo las pendientes.

### 3) Lista de pruebas unitarias a escribir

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