Introducción: Evolución y Alcance del Proyecto
En la instancia inicial del proyecto, el objetivo principal fue diseñar un sistema de recomendaciones enfocado en el ámbito nacional, estructurado con una base de datos de (aproximadamente 40 maratones de Argentina) y utilizando modelos básicos de objetos.
Sin embargo, a medida que avanzamos en la cursada y fuimos incorporando nuevas estructuras de datos avanzadas —tales como Árboles BST y AVL, Árboles Generales, Grafos (BFS y DFS), Heaps (Colas de Prioridad) y Algoritmos de Camino Mínimo (Dijkstra)— comprendí que estas herramientas alcanzan su máximo potencial y justificación técnica cuando operan sobre un volumen de datos mucho mayor y más diverso.
Por este motivo, decidí rediseñar el proyecto hacia un alcance internacional. Actualmente, el sistema procesa un conjunto de datos masivo y actualizado que abarca maratones tanto de todo el país como de los circuitos más importantes del mundo. Esto convierte a "CORRER MÁS" en una plataforma útil tanto para corredores amateurs que buscan informarse sobre carreras cercanas, como para atletas de élite que planifican competencias internacionales.
Finalmente, para garantizar una experiencia de usuario fluida, toda esta arquitectura de estructuras complejas se unificó en un menú interactivo en consola con una interfaz intuitiva, permitiendo realizar búsquedas optimizadas, explorar categorías jerárquicas, analizar redes de circuitos, calcular rutas de optimización y consultar rankings de forma inmediata.

- Desarrollo e Implementación de Estructuras y Algoritmos
. Árboles de Búsqueda (BST y AVL)
Propósito: Permitir la búsqueda eficiente de maratones por nombre o ciudad. El Árbol Binario de Búsqueda (BST) provee una organización jerárquica básica de O(log N) en promedio, mientras que el Árbol AVL asegura el balanceo automático de sus alturas para evitar el peor caso de degradación lineal, garantizando siempre la eficiencia óptima en las consultas.
. Árbol General (Categorías de Eventos)
Propósito: Modelar las jerarquías y clasificaciones del dominio de running (por ejemplo, separando eventos de Calle de Trail / Montaña, y subdividiéndolos en distancias de 10K, 21K, 42K y Ultra Trail), permitiendo recorridos en amplitud para explorar la taxonomía completa.
. Colas de Prioridad (Heaps) y Ranking Dinámico (Top-N)
Propósito: Gestionar un ranking dinámico de las mejores maratones (Top 5) basándose en funciones de prioridad (como el rating y la popularidad). El uso de un Max-Heap evita tener que ordenar todo el conjunto de datos repetidamente, extrayendo el elemento máximo de forma directa en tiempo O(1) para la consulta de la cima y O(log N) para la reestructuración.
. Redes y Recorridos en Grafos (BFS y DFS)
Propósito: Modelar los circuitos y conexiones entre maratones y puntos de entrenamiento como una red de grafos no dirigidos mediante listas de adyacencia.
BFS (Búsqueda en Anchura): Utiliza una Cola (FIFO) para explorar la red por niveles, ideal para calcular circuitos cercanos o de menor distancia.
DFS (Búsqueda en Profundidad): Utiliza una Pila (LIFO) para agotar los caminos en profundidad mediante backtracking, permitiendo analizar rutas de entrenamiento exhaustivas.
. Camino Mínimo y Optimización (Dijkstra)
Definición de "Costo": El peso de las aristas representa la distancia geográfica en kilómetros o el esfuerzo acumulado entre circuitos.
Justificación del Algoritmo: Se seleccionó Dijkstra debido a que el grafo es pesado con aristas de valores estrictamente positivos, permitiendo hallar la ruta óptima de menor costo acumulado desde un origen dado.Complejidad: Presenta una complejidad temporal eficiente de O(|E|log|V|) al utilizar colas de prioridad con heapq.
. Análisis de Rendimiento y Tiempos (Benchmark)Se implementó un módulo independiente de medición de tiempos (time) para contrastar empíricamente la eficiencia teórica de la búsqueda secuencial (O(N)) frente a las estructuras indexadas y balanceadas (O(log N)), demostrando el rendimiento superior de los árboles y heaps a medida que el volumen de datos (N) escala.

3. Conclusión
La integración modular del proyecto —con un menú principal interactivo (main.py), un script independiente de métricas de rendimiento, y cada estructura aislada en su propia librería y respaldada mediante control de versiones en Git/GitHub— permitió cumplir rigurosamente con todos los lineamientos y especificaciones técnicas de la cátedra, consolidando un software robusto, escalable y de alta eficiencia algorítmica.

