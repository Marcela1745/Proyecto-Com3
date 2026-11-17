Análisis — Camino Mínimo y Optimización (Dijkstra)
1. Definición de "Costo" en nuestro Dominio En el contexto del sistema de recomendaciones de running y maratones, las conexiones entre los diferentes circuitos o puntos de entrenamiento forman una red ponderada. Definimos el costo de una arista como la distancia geográfica en kilómetros o el esfuerzo acumulado entre dos circuitos consecutivos.
Un menor valor en el peso de la arista indica menor distancia o menor brecha de dificultad entre los recorridos.
Esto permite modelar rutas progresivas de entrenamiento donde el corredor optimiza el desplazamiento o el esfuerzo físico entre maratones.

2. Justificación del Algoritmo Seleccionado (Dijkstra)
Para resolver la optimización de rutas, se implementó el algoritmo de Dijkstra, justificado formalmente por las propiedades del grafo:
Naturaleza de los pesos: La red de maratones posee pesos en las aristas que son estrictamente positivos (no existen distancias ni desniveles negativos).
Tipo de grafo: Se modeló como un grafo no dirigido pesado, donde las rutas pueden transitarse en ambos sentidos y cada tramo tiene un costo métrico asociado.
Densidad: Dado que los circuitos de running se conectan con un subconjunto cercano de puntos y no de forma universal con todos los demás, el grafo presenta una baja densidad (grafo disperso). Ante este escenario, Dijkstra resulta altamente eficiente frente a alternativas de grafos completos.

3. Análisis de Complejidad
Complejidad Temporal: Utilizando una cola de prioridad eficiente (heapq), el algoritmo de Dijkstra opera con un tiempo de ejecución de O(|E|log |V|), donde |E| representa la cantidad de aristas (conexiones) y |V| la cantidad de vértices (maratones/circuitos). 
Esto garantiza un rendimiento óptimo incluso si la base de datos de eventos crece exponencialmente.Complejidad Espacial: Requiere de O(|V|) de memoria auxiliar para almacenar los vectores de distancias mínimas, el conjunto de nodos visitados y la estructura de la cola de prioridad.