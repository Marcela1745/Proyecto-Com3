Análisis — Algoritmos de Recorrido en Grafos (DFS y BFS)
1. ¿Qué resolvimos?
Incorporamos los algoritmos fundamentales de recorrido en grafos (DFS o Depth-First Search, y BFS o Breadth-First Search) vistos en las clases teóricas de la materia. Estos algoritmos permiten explorar y conectar de forma lógica las maratones, rutas y circuitos dentro de nuestro sistema de recomendaciones de running.   

2. Modelado y Estructura del Grafo
Para modelar la red de maratones y puntos de entrenamiento, utilizamos una representación mediante lista de adyacencias (diccionario en Python), donde cada vértice representa una maratón o circuito y sus aristas representan conexiones directas o rutas transitables entre ellos.

3. Implementación de los Algoritmos
El código fue estructurado en dos partes independientes y reutilizables para facilitar su posterior integración en el sistema principal:

A. Búsqueda en Profundidad (DFS)
Utiliza una estructura de Pila (LIFO: Last In, First Out) para agotar los caminos en profundidad antes de retroceder (backtracking).   
                        
B. Búsqueda en Anchura (BFS)
Utiliza una estructura de Cola (FIFO: First In, First Out) para explorar el grafo por "niveles" o en forma de onda expansiva a partir de un nodo de origen, ideal para calcular distancias mínimas o circuitos cercanos.   



4. Análisis de Complejidad
Complejidad Temporal: 
O(∣V∣+∣E∣) tanto para DFS como para BFS utilizando listas de adyacencia, ya que cada vértice y cada arista se procesan a lo sumo una vez.   


Complejidad Espacial: 
O(∣V∣) para almacenar el conjunto de visitados y la estructura auxiliar (pila o cola).

5. Conclusión
La incorporación conceptual y modular de DFS y BFS deja preparado al sistema de recomendaciones de running para futuras funcionalidades avanzadas (como sugerir rutas conectadas de entrenamiento, agrupar maratones por regiones o detectar componentes conexas), cumpliendo con los requisitos metodológicos de la cátedra sin alterar la ejecución actual del software.   
