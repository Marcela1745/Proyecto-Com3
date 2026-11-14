Análisis TP6 — Incorporación de Heaps (Montículos / Colas de Prioridad)

1. ¿Qué resolvimos?
En esta etapa del proyecto Correr Más, incorporamos una estructura de datos tipo Heap (Montón Binario), específicamente un Max-Heap, para resolver de manera sumamente eficiente la funcionalidad de obtener el Top de mejores maratones basadas en su puntaje (rating).Mientras que para las búsquedas individuales utilizamos Árboles BST y AVL, para consultar rankings ordenados o elementos con mayor prioridad (como las maratones mejor valoradas a nivel mundial o nacional) sin necesidad de ordenar toda la colección de punta a punta, el Heap representa la solución algorítmica ideal.

2. ¿Cómo funciona un Heap (Montón Binario)?
Un Heap es un árbol binario casi completo que cumple con la propiedad de orden de heap:Max-Heap: El valor de cada nodo padre es siempre mayor o igual que el de sus hijos. Por lo tanto, el elemento con mayor prioridad (la maratón con el rating más alto) se encuentra ubicado siempre en la raíz del árbol (posición 0 de la estructura).Representación interna: Se implementa de forma eficiente utilizando una lista (arreglo) de Python, donde mediante fórmulas matemáticas se calculan los índices de los padres y de los hijos izquierdo y derecho:
Índice del padre: padre(i) = [(i - 1)/2]
Hijo izquierdo: 2i + 1
Hijo derecho: 2i + 2
Mecanismos de reordenamiento:Flotar (_flotar): Al insertar un nuevo elemento al final de la lista, este sube comparándose con su padre si su rating es mayor, hasta restaurar la propiedad del heap.
Hundir (_hundir): Al extraer el elemento máximo (la raíz), el último elemento pasa a ocupar su lugar y desciende comparándose con sus hijos para acomodarse correctamente.

3. ¿Cómo lo implementé y agregué al sistema? 
Creación del módulo (estructuras/heap.py): Desarrolle la clase MaxHeapMaratones conteniendo los métodos fundamentales: insertar(maraton), extraer_maximo(), ver_tope() y los métodos auxiliares de reestructuración (_flotar, _hundir).
Integración en la Interfaz / Menú (main.py): Agregamos una opción específica en el menú principal de la consola (ui/terminal.py o main.py) que instancia el Max-Heap, carga todas las maratones del sistema (tanto nacionales como internacionales) y extrae de manera ordenada el Top 5 de mejores maratones del mundo de forma inmediata.

4. Análisis de Tiempos y Complejidad Big-O
El uso del Heap optimiza drásticamente las operaciones relacionadas con prioridades en comparación con listas tradicionales u otros métodos de ordenamiento global:

Operación                Complejidad Temporal (Big-O)     Descripción / Comportamiento

Ver Tope (Máximo)        (O)(1)                           Acceso inmediato al elemento con mayor rating ubicado en la raíz.
Insertar elemento        O(log n)                         Inserta al final y "flota" logarítmicamente hacia su posición correcta.
Extraer máximo           O(log n)                         Remueve la raíz y reacomoda el heap mediante el método "hundir".
Construcción (Heapify)   O(n)                             Construye la estructura completa a partir de una lista desordenada de manera lineal.

Comparativa frente a ordenar la lista: Si hubiéramos querido obtener el Top 5 ordenando toda la lista de maratones mediante algoritmos de ordenamiento tradicionales, el costo computacional habría sido de O(n log n)$. Con el Heap, insertar y extraer los K mejores elementos se realiza con un rendimiento muy superior y controlado.

5. Conclusión
La incorporación del Max-Heap completa de manera excelente el ecosistema de estructuras de datos de nuestro sistema de recomendación Correr Más.
Demuestra que cada estructura tiene un propósito específico:
*Las listas y archivos JSON actúan como capa de persistencia y almacenamiento estático.
*Los Árboles BST y AVL garantizan búsquedas alfabéticas eficientes de tipo logarítmico (O(log n)).
*Los Grafos (BFS/DFS) permiten modelar redes y conexiones de circuitos.
*Los Heaps resuelven a la perfección la gestión de prioridades y rankings, permitiendo extraer las mejores opciones del mundo de manera óptima e inmediata.
6. Dificultades o dudas superadas
Manejo de índices en listas: Asegurar que las fórmulas de los hijos izquierdo y derecho no excedieran los límites del tamaño del arreglo durante las operaciones de hundimiento (_hundir).
Criterio de comparación: Configurar correctamente las lambdas y comparaciones basadas específicamente en el atributo rating de los objetos Maraton para que el Max-Heap priorizara de forma correcta las calificaciones más altas (por ejemplo, calif. 5.0 sobre 4.5).