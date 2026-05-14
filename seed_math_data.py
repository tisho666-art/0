import json
import os

banco_reactivos = []
id_counter = 1

def add_q(materia, tema, subtema, tipo, nivel, enunciado, opciones, rc, just, ref):
    global id_counter
    banco_reactivos.append({
        "id": id_counter,
        "materia": materia,
        "tema": tema,
        "subtema": subtema,
        "tipo": tipo,
        "nivel": nivel,
        "enunciado": enunciado,
        "opciones": opciones,
        "respuesta_correcta": rc,
        "justificacion": just,
        "referencia": ref,
        "es_caso": False,
        "caso_id": None
    })
    id_counter += 1

# MATERIA 1: Aritmética
for i in range(10):
    add_q("Aritmética", "Números Reales", "Operaciones Básicas", "opcion_multiple", "basico",
          f"¿Cuál es el resultado de la operación: {i+2} + 3 * {i+4} - {i}?",
          [f"A) {i+2 + 3*(i+4) - i}", f"B) {(i+2+3)*(i+4) - i}", f"C) {i+2 + 3*i + 4}", f"D) {10*i}"],
          f"A) {i+2 + 3*(i+4) - i}",
          "Se debe respetar la jerarquía de operaciones (multiplicación antes que suma y resta).",
          "Baldor (2007), Aritmética, Cap. 2, p. 45")
for i in range(5):
    add_q("Aritmética", "Fracciones", "Suma de fracciones", "desarrollo", "intermedio",
          f"Calcula el resultado en forma decimal de la siguiente suma de fracciones: 1/2 + {i+1}/4",
          [],
          str(0.5 + (i+1)/4),
          "Convertir las fracciones a un denominador común o a decimal y sumar.",
          "Baldor (2007), Aritmética, Cap. 5, p. 87")
for i in range(5):
    add_q("Aritmética", "Proporcionalidad", "Regla de Tres", "caso_integrador", "avanzado",
          f"Si {i+2} trabajadores construyen un muro en {i+5} días, ¿cuántos días tardarán {(i+2)*2} trabajadores?",
          [f"A) {(i+5)/2}", f"B) {(i+5)*2}", f"C) {i+5}", f"D) {(i+5)/4}"],
          f"A) {(i+5)/2}",
          "Es un problema de proporcionalidad inversa. Al doble de trabajadores, la mitad del tiempo.",
          "Baldor (2007), Aritmética, Cap. 10, p. 120")

# MATERIA 2: Álgebra
for i in range(10):
    add_q("Álgebra", "Ecuaciones", "Primer Grado", "opcion_multiple", "intermedio",
          f"Resuelve la ecuación: 2x + {i} = {i+10}",
          [f"A) x = 5", f"B) x = {10/2}", f"C) x = 10", f"D) x = 2"],
          f"A) x = 5",
          "Se resta el término independiente y se divide entre el coeficiente de x.",
          "Baldor (2019), Álgebra, 4a. ed., Cap. 7")
for i in range(5):
    add_q("Álgebra", "Polinomios", "Factorización", "desarrollo", "avanzado",
          f"Factoriza la siguiente expresión algebraica: x^2 + {i+2}x + {i+1}",
          [],
          f"(x+1)*(x+{i+1})",
          "Buscar dos números que sumados den el coeficiente de x y multiplicados el término independiente.",
          "Jonard Pérez (2013), Álgebra, p. 102")
for i in range(5):
    add_q("Álgebra", "Sistemas", "Ecuaciones Lineales", "caso_integrador", "intermedio",
          f"Encuentra el valor de x en el sistema: x + y = {i+10}; x - y = {i+2}",
          [f"A) x = {i+6}", f"B) x = {i+4}", f"C) x = {i+8}", f"D) x = {i+2}"],
          f"A) x = {i+6}",
          "Sumando ambas ecuaciones se elimina la y, resultando 2x = 2i + 12, por lo tanto x = i + 6.",
          "Jonard Pérez (2013), Álgebra, p. 140")

# MATERIA 3: Matemáticas I
for i in range(10):
    add_q("Matemáticas I", "Aritmética", "Operaciones Básicas", "opcion_multiple", "basico",
          f"Un tren viaja a {60 + i*10} km/h. ¿Cuántos km recorrerá en 3 horas?",
          [f"A) {(60 + i*10)*3}", f"B) {(60 + i*10)*2}", f"C) {(60 + i*10)*4}", f"D) {100 + i*10}"],
          f"A) {(60 + i*10)*3}",
          "Se utiliza la fórmula de movimiento rectilíneo uniforme: d = v * t.",
          "Garrido Méndez et al. (2015), Matemáticas I, SEP.")
for i in range(5):
    add_q("Matemáticas I", "Geometría", "Áreas", "desarrollo", "intermedio",
          f"Calcula el área de un triángulo con base {i+4} y altura {i+6}.",
          [],
          str((i+4)*(i+6)/2),
          "El área de un triángulo es (base * altura) / 2.",
          "Garrido Méndez et al. (2015), Matemáticas I, SEP.")
for i in range(5):
    add_q("Matemáticas I", "Sucesiones", "Progresiones Aritméticas", "caso_integrador", "avanzado",
          f"Dada la progresión {i}, {i+3}, {i+6}... ¿Cuál es el término en la posición 10?",
          [f"A) {i+27}", f"B) {i+30}", f"C) {i+24}", f"D) {i+33}"],
          f"A) {i+27}",
          "La fórmula general es a_n = a_1 + (n-1)d. a_10 = i + (9)(3) = i + 27.",
          "Garrido Méndez et al. (2015), Matemáticas I, SEP.")

# MATERIA 4: Matemáticas II
for i in range(10):
    add_q("Matemáticas II", "Geometría", "Perímetros", "opcion_multiple", "basico",
          f"Un rectángulo tiene ancho {i+2} y largo {i+8}. ¿Cuál es su perímetro?",
          [f"A) {2*(i+2) + 2*(i+8)}", f"B) {(i+2)*(i+8)}", f"C) {i+10}", f"D) {2*i+10}"],
          f"A) {2*(i+2) + 2*(i+8)}",
          "El perímetro de un rectángulo es la suma de todos sus lados (2*ancho + 2*largo).",
          "Conamat (2009), Matemáticas simplificadas, 2a. ed.")
for i in range(5):
    add_q("Matemáticas II", "Trigonometría", "Teorema de Pitágoras", "desarrollo", "intermedio",
          f"En un triángulo rectángulo, los catetos miden 3 y 4. Calcula la hipotenusa.",
          [],
          "5",
          "Se aplica a^2 + b^2 = c^2. 3^2 + 4^2 = 9 + 16 = 25. La raíz de 25 es 5.",
          "Conamat (2009), Matemáticas simplificadas, 2a. ed.")
for i in range(5):
    add_q("Matemáticas II", "Geometría Analítica", "Distancia entre puntos", "caso_integrador", "avanzado",
          f"Calcula la distancia entre (0, 0) y (0, {i+5}).",
          [f"A) {i+5}", f"B) {i+4}", f"C) {i+6}", f"D) {(i+5)**2}"],
          f"A) {i+5}",
          "Están en el mismo eje Y, la distancia es simplemente la diferencia de ordenadas.",
          "Conamat (2009), Matemáticas simplificadas, 2a. ed.")

# MATERIA 5: Probabilidad y Estadística I
for i in range(10):
    add_q("Probabilidad y Estadística I", "Estadística Descriptiva", "Medidas de Tendencia", "opcion_multiple", "basico",
          f"Calcula la media aritmética del conjunto: 2, 4, 6, {i+8}",
          [f"A) {(2+4+6+i+8)/4}", f"B) {(2+4+6+i+8)/3}", f"C) {i+8}", f"D) 4"],
          f"A) {(2+4+6+i+8)/4}",
          "La media es la suma de los valores dividida entre el número total de datos.",
          "Estrada Rivera et al. (2016). Probabilidad y estadística I.")
for i in range(5):
    add_q("Probabilidad y Estadística I", "Probabilidad", "Regla de Laplace", "desarrollo", "intermedio",
          f"Al lanzar un dado estándar (6 caras), ¿cuál es la probabilidad de que caiga {min(i+1, 6)}?",
          [],
          str(1/6),
          "Casos favorables (1) dividido entre casos posibles (6).",
          "Estrada Rivera et al. (2016). Probabilidad y estadística I.")
for i in range(5):
    add_q("Probabilidad y Estadística I", "Estadística", "Varianza", "caso_integrador", "avanzado",
          f"Si la varianza de un conjunto es {i+16}, ¿cuál es la desviación estándar?",
          [f"A) {(i+16)**0.5}", f"B) {i+16}", f"C) {(i+16)**2}", f"D) {(i+16)/2}"],
          f"A) {(i+16)**0.5}",
          "La desviación estándar es la raíz cuadrada positiva de la varianza.",
          "Estrada Rivera et al. (2016). Probabilidad y estadística I.")

import math

# MATERIA 6: Probabilidad y Estadística II
for i in range(10):
    add_q("Probabilidad y Estadística II", "Combinatoria", "Permutaciones", "opcion_multiple", "intermedio",
          f"¿De cuántas formas se pueden ordenar {i+3} libros en un estante?",
          [f"A) {math.factorial(i+3)}", "B) 10", "C) 12", "D) 15"],  # Placeholder visual
          f"A) {math.factorial(i+3)}",
          "El número de ordenaciones posibles es el factorial del número de elementos (n!).",
          "Martínez López et al. (2016). Probabilidad y estadística II.")
for i in range(5):
    add_q("Probabilidad y Estadística II", "Probabilidad", "Eventos Independientes", "desarrollo", "avanzado",
          f"Al lanzar dos monedas, ¿cuál es la probabilidad de obtener dos caras (formato decimal)?",
          [],
          "0.25",
          "La probabilidad es (1/2) * (1/2) = 1/4 = 0.25.",
          "Martínez López et al. (2016). Probabilidad y estadística II.")
for i in range(5):
    add_q("Probabilidad y Estadística II", "Distribuciones", "Binomial", "caso_integrador", "intermedio",
          f"Un examen tiene {i+5} preguntas de verdadero/falso. ¿Cuántos resultados posibles existen?",
          [f"A) {2**(i+5)}", f"B) {(i+5)*2}", f"C) {i+5}", f"D) {(i+5)**2}"],
          f"A) {2**(i+5)}",
          "Por el principio fundamental del conteo, cada pregunta tiene 2 opciones, por lo tanto 2^n.",
          "Martínez López et al. (2016). Probabilidad y estadística II.")

# MATERIA 7: Probabilidad y Estadística III
for i in range(10):
    add_q("Probabilidad y Estadística III", "Inferencia", "Intervalos", "opcion_multiple", "avanzado",
          f"Para un nivel de confianza del 95%, el valor de Z utilizado es aproximadamente:",
          ["A) 1.96", "B) 2.58", "C) 1.64", "D) 1.28"],
          "A) 1.96",
          "Es un valor estándar de la distribución normal para un área de 0.475 en cada cola.",
          "Sánchez, Octavio (2022). Probabilidad y estadística.")
for i in range(5):
    add_q("Probabilidad y Estadística III", "Hipótesis", "Pruebas T", "desarrollo", "intermedio",
          f"Si n={i+10}, ¿cuántos grados de libertad tiene una prueba t de Student de una muestra?",
          [],
          str(i+9),
          "Los grados de libertad para una muestra son n - 1.",
          "Sánchez, Octavio (2022). Probabilidad y estadística.")
for i in range(5):
    add_q("Probabilidad y Estadística III", "Muestreo", "Tamaño Muestra", "caso_integrador", "avanzado",
          f"Aumentar el tamaño de la muestra de 100 a 400 reduce el error estándar a la:",
          ["A) Mitad", "B) Cuarta parte", "C) Tercera parte", "D) No cambia"],
          "A) Mitad",
          "El error estándar es inversamente proporcional a la raíz de n. Raíz de 400 es el doble que de 100.",
          "Sánchez, Octavio (2022). Probabilidad y estadística.")

# MATERIA 8: Probabilidad y Estadística IV
for i in range(10):
    add_q("Probabilidad y Estadística IV", "Correlación", "Pearson", "opcion_multiple", "intermedio",
          f"Si el coeficiente de correlación de Pearson r = -1, la relación es:",
          ["A) Lineal negativa perfecta", "B) Lineal positiva perfecta", "C) Nula", "D) No lineal"],
          "A) Lineal negativa perfecta",
          "r = -1 indica correlación negativa perfecta. Las variables se mueven en dirección exactamente opuesta.",
          "Sánchez, Octavio (2022). Probabilidad y estadística.")
for i in range(5):
    add_q("Probabilidad y Estadística IV", "Regresión", "Lineal Simple", "desarrollo", "avanzado",
          f"En la ecuación y = {i+2}x + {i+5}, si x=0, ¿cuál es el valor estimado de y?",
          [],
          str(i+5),
          "Al sustituir x=0, queda únicamente la ordenada al origen (intercepto).",
          "Sánchez, Octavio (2022). Probabilidad y estadística.")
for i in range(5):
    add_q("Probabilidad y Estadística IV", "ANOVA", "Varianza", "caso_integrador", "avanzado",
          f"En un ANOVA, si el valor p es menor a 0.05, usualmente se:",
          ["A) Rechaza la hipótesis nula", "B) Acepta la hipótesis nula", "C) Invalida la prueba", "D) Repite el experimento"],
          "A) Rechaza la hipótesis nula",
          "Un p-valor menor al nivel de significancia indica que hay diferencia estadísticamente significativa.",
          "Sánchez, Octavio (2022). Probabilidad y estadística.")

output = "reactivos_matematicas = " + json.dumps(banco_reactivos, indent=4, ensure_ascii=False) + "\n"

with open(os.path.join(os.path.dirname(__file__), 'data_matematicas.py'), 'w', encoding='utf-8') as f:
    f.write(output)
print("Archivo data_matematicas.py generado con éxito.")
