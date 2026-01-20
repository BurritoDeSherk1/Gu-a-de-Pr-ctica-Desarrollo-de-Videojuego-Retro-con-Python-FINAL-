# 🎮 DOCUMENTACIÓN TÉCNICA EXTENDIDA  
## CONTRA – Stage 1  
### Videojuego 2D desarrollado en Python con Pygame

---

## 1. Introducción

El presente documento corresponde a la **documentación técnica completa** del videojuego **CONTRA – Stage 1**, desarrollado en el lenguaje de programación **Python**, utilizando la librería **Pygame**.

El objetivo principal del proyecto es recrear, a nivel académico, un videojuego de acción y plataformas en 2D inspirado en el clásico *Contra* de la consola NES, implementando mecánicas fundamentales como movimiento lateral, salto, disparo multidireccional, enemigos, power-ups, colisiones y un sistema de vidas.

Este proyecto fue desarrollado con fines educativos, aplicando conceptos de **programación estructurada**, control de eventos, animación por sprites y lógica de videojuegos.

---

## 2. Información General del Proyecto

- **Nombre del juego:** CONTRA – Stage 1  
- **Lenguaje:** Python  
- **Librería gráfica:** Pygame  
- **Paradigma:** Programación Estructurada  
- **Tipo de juego:** Acción / Plataformas 2D  
- **Resolución:** 800 x 500 píxeles  
- **FPS:** 60  

---

## 3. Captura del Juego

📸 **Captura del juego en ejecución**  
*(Aquí se debe insertar una imagen real del juego, ya sea mostrando el menú principal o una escena durante la partida)*

---

## 4. Paradigma de Programación Utilizado

### 4.1 Programación Estructurada

El videojuego fue desarrollado utilizando el paradigma de **Programación Estructurada**.

#### Justificación del Paradigma:

- El programa está construido a partir de **funciones**, **variables globales** y **estructuras de control**.
- No se utilizan clases ni objetos, por lo que no se aplica Programación Orientada a Objetos.
- El flujo del programa se controla mediante:
  - Bucles (`while`, `for`)
  - Condicionales (`if`, `elif`, `else`)
- Este enfoque permite:
  - Comprender fácilmente el flujo del juego.
  - Tener control directo sobre cada sistema del juego.
  - Facilitar la depuración y el aprendizaje académico.

Este paradigma resulta adecuado para proyectos introductorios e intermedios de desarrollo de videojuegos.

---

## 5. Arquitectura General del Código

El código se encuentra organizado en **bloques lógicos**, claramente delimitados por comentarios, lo que mejora la legibilidad y mantenimiento del proyecto.

Las secciones principales son:

1. Importación de librerías  
2. Inicialización de Pygame  
3. Configuración de ventana y FPS  
4. Menú principal  
5. Carga de sprites  
6. Definición del jugador  
7. Sistema de disparo  
8. Enemigos  
9. Power-ups  
10. Colisiones  
11. Dibujado en pantalla  
12. Bucle principal del juego  

---

## 6. Importación de Librerías

```python
import pygame
import sys
import math
import random
