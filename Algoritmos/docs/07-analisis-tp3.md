# Análisis TP3 — Árbol Binario de Búsqueda
## 1. ¿Qué resolvimos?
Incorporamos un **árbol binario de búsqueda (BST)** que vimos en clase para resolver la
búsqueda por [atributo elegido, ej: nombre] de forma más eficiente.
## 2. Clave de ordenamiento
["El usuario busca por nombre, así que ordenamos por nombre para que la búsqueda sea directa."]
## 3. Prueba del árbol
Salida de `python algoritmos/probar_bst.py`:
## 3. Prueba del árbol
Salida de `python -m Algoritmos.probar_bst`:
# Análisis TP3 — Árbol Binario de Búsqueda

## 1. ¿Qué resolvimos?
Incorporamos un **árbol binario de búsqueda (BST)** para resolver la búsqueda por **nombre** de las maratones de forma más eficiente.

## 2. Clave de ordenamiento
El usuario busca por el nombre de la maratón, por lo que ordenamos las claves convirtiendo el texto a minúsculas (`nombre.lower()`) para garantizar que la búsqueda sea directa e insensible a mayúsculas o minúsculas.

## 3. Prueba del árbol
Salida obtenida de `python -m Algoritmos.probar_bst`:

```text
Altura del árbol: 5

--- inorder (ordenado alfabéticamente) ---
10K San Silvestre [10k] - CABA (2026) ★4.2
21K de Córdoba [21k] - Córdoba (2026) ★4.6
42K Rosario [42k] - Rosario (2026) ★4.4
Carrera UnAB 5K [5k] - Almirante Brown (2026) ★4.7
Eco Cross Parque Pereyra [23k] - La Plata (2026) ★4.6
Maratón del Desierto [15k] - Pinamar (2026) ★4.3
Maratón Internacional de Buenos Aires [42k] - CABA (2026) ★4.9
Maratón Nocturna de Mendoza [10k] - Mendoza (2026) ★4.5
Media Maratón de Buenos Aires [21k] - CABA (2026) ★4.8
Media Maratón de Mar del Plata [21k] - Mar del Plata (2026) ★4.7
Ultra Trail Bariloche [50k] - Bariloche (2026) ★4.9

--- preorder ---
Maratón Internacional de Buenos Aires
21K de Córdoba
10K San Silvestre
Carrera UnAB 5K
42K Rosario
Maratón del Desierto
Eco Cross Parque Pereyra
Media Maratón de Buenos Aires
Maratón Nocturna de Mendoza
Ultra Trail Bariloche
Media Maratón de Mar del Plata

--- postorder ---
10K San Silvestre
42K Rosario
Eco Cross Parque Pereyra
Maratón del Desierto
Carrera UnAB 5K
21K de Córdoba
Maratón Nocturna de Mendoza
Media Maratón de Mar del Plata
Ultra Trail Bariloche
Media Maratón de Buenos Aires
Maratón Internacional de Buenos Aires

--- búsquedas ---
Buscar 'maratón de buenos aires': None
Buscar 'zzz': None

## 4. Comparacion de tiempos
En la tabla siguiente, los tiempos son reales, sacados con nuestro
script `algoritmos/medir_tiempos.py`.
| N elementos | Secuencial (ms) | Binaria (ms) | Árbol BST (ms) |
| 11          | [0.013828]      | [0.008345]   | [0.011683] |
| 100         | [0.239372]      | [0.012559]   | [0.023603] |
| 1.000       | [0.839233]      | [0.027657]   | [0.159740] |
| 5.000       | [3.155470]      | [0.012398]   | [0.469685] |

## 5. Análisis de complejidad
- **Búsqueda secuencial:** O(n). Recorre toda la lista en el peor caso.
- **Búsqueda binaria:** O(log n) pero exige lista ordenada (ordenar cuesta O(n log n) una s
- **Búsqueda en árbol:** O(log n) promedio si el árbol está balanceado;
O(n) en el peor caso si está degenerado (como una lista).
- **Inserción en árbol:** O(log n) promedio, O(n) peor caso.
- **Recorridos (inorder, preorder, postorder):** O(n), porque visitan cada nodo 1 vez.

## 6. Conclusión
Nos quedamos con la estructura de **Árbol Binario de Búsqueda (BST)**.

A medida que el volumen de datos aumenta, la diferencia de rendimiento se vuelve evidente: para **5.000 elementos**, la búsqueda secuencial tarda **3.155470 ms**, mientras que el Árbol BST realiza la búsqueda en apenas **0.469685 ms**, demostrando una eficiencia logarítmica (O(\log N)) sustancialmente superior frente al crecimiento lineal (O(N)) de la lista.

Si bien la búsqueda binaria tradicional en lista ordenada registra tiempos similares, el **Árbol BST** es la mejor opción para nuestro sistema de recomendación de maratones porque:
1. Permite **insertar y eliminar elementos dinámicamente** manteniendo la estructura organizada sin necesidad de reordenar toda la lista en memoria.
2. El costo computacional de construir el árbol se paga **una sola vez** durante la carga inicial de los datos, volviendo casi instantáneas todas las búsquedas frecuentes posteriores realizadas por los usuarios
## 7. Errores o dudas que tuvimos y cómo los resolvimos

Durante el desarrollo de esta entrega me encontre con varios inconvenientes técnicos que fui y corrigiendo paso a paso para poder resolverlos:

 **Error de importación de módulos (`ModuleNotFoundError: No module named 'TP01modeloMaraton'`):**
   - **Problema: Al intentar ejecutar los scripts ubicados dentro de la carpeta `Algoritmos/` directamente con `python Algoritmos/medir_tiempos.py`, Python cambiaba la ruta relativa de trabajo y no lograba ubicar la clase `Maraton` definida en la raíz del proyecto.
   - **Solución:** Lo resolvi utilizando la sintaxis de módulos de Python desde la raíz del proyecto mediante el comando `python -m Algoritmos.medir_tiempos`. Además, agregue al inicio del script la manipulación del `sys.path` (`sys.path.append(...)`) para asegurar que el intérprete reconozca siempre las carpetas principales del proyecto.


. **Ejecución de código desactualizado por archivos de caché (`__pycache__` / `.pyc`):**
   - **Problema:** Al realizar modificaciones en el código fuente de los algoritmos y guardar con `Ctrl + S`, la consola seguía mostrando los resultados del código anterior sin refrescar los cambios. Esto ocurría porque Python continuaba leyendo los archivos precompilados en la carpeta `__pycache__`.
   - **Solución:** Eliminamos la carpeta `__pycache__` del proyecto, cerramos la sesión activa de la terminal con el ícono del tacho de basura en VS Code y abrimos una terminal limpia (`Terminal -> New Terminal`) para obligar a Python a reinterpretar todo el código desde cero.

 **Confusión por duplicación de archivos en la carpeta `estructuras/`:**
   - **Problema:** Existían archivos duplicados o mal nombrados (como `arbolbinar...`) que generaban confusión al importar la estructura `ArbolBST`.
   - **Solución:** Limpiamos la arquitectura del proyecto borrando las copias residuales y manteniendo de manera estándar un único archivo principal llamado `arbolbinario.py`.

 **Error de variables no definidas (`NameError: name 'cargar_datos' is not defined`):**
   - **Problema:** Al actualizar la función principal `main()` para medir múltiples tamaños de datos ($N = 10, 100, 1000, 5000$), se borraron accidentalmente las funciones auxiliares de carga y medición dentro del script `medir_tiempos.py`.
   - **Solución:** Reestructuramos completamente el archivo integrando en un solo bloque coherente las funciones `cargar_datos()`, `medir_secuencial()`, `medir_binaria()`, `medir_arbol()` y el bucle de prueba a escala dentro de `main()`.

 **Sensibilidad a mayúsculas y minúsculas en las búsquedas:**
   - **Problema:** Si el usuario buscaba el nombre de una maratón en minúsculas y en el JSON estaba guardada con mayúsculas, el árbol o la búsqueda binaria no encontraban la coincidencia.
   - **Solución:** Normalizamos las claves de búsqueda e inserción utilizando la función `.lower()` mediante expresiones `lambda e: e.nombre.lower()`, logrando así búsquedas insensibles a mayúsculas/minúsculas.