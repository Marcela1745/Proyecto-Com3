# Propuesta del Proyecto
## Nombre del proyecto
CorrerMas, Sistema de Recomendacion de Maratones
## Dominio elegido
Maratones y Carreras de Running. Elegimos este dominio porque uno de los integrantes practica este deporte asi que contamos con buena informacion para crear el sistema.
## Problema que resuelve
Trata de un sistema que permitira a los corredores de distintos niveles encontrar competencias adecuadas segun distancias (5k, 7k,10k,21k,42k), tipo de terreno y localidad.
¿Qué necesidad real tiene el usuario?

## Usuario objetivo
( Corredor amateur de 25 a 45 años que busca planificar su calendario de carreras del año y necesita filtrar competencias por distancia y ciudad.)
## 5 funcionalidades iniciales
1. Buscar maratón por nombre o ciudad
2. Listar todas las maratones disponibles
3. Filtrar por categoría (distancia: 5k, 10k, 21k, 42k)
4. Ver competencias relacionadas por provincia/ubicación
5. Ver Top N maratones mejor valoradas por los corredores

## Ejemplo de interacción (boceto de consola)
=== SISTEMA DE RECOMENDACIÓN DE MARATONES ===
1. Buscar maratón
2. Listar maratones
3. Filtrar por distancia (categoría)
0. Salir
Opción: 3
Distancia a filtrar (ej. 21k): 21k
- Maratón de Buenos Aires (21k) - CABA 4.8

## Diagrama inicial de clases
[Maraton] ---> [SistemaRecomendador]
- nombre        - lista_maratones
- distancia     - buscar()
- ciudad        - filtrar()
- rating