# Módulo Competencias Matemáticas (SPEN 2026)

Este módulo ha sido añadido de forma inocua a la aplicación principal, cumpliendo estrictamente con el requisito de **no modificar código original destructivamente**.

## Contenido

El módulo incluye un banco de **160 reactivos** (20 para cada una de las 8 áreas evaluadas) apegados fielmente al formato y nivel del **EGEL CENEVAL**. Las preguntas cubren las 8 materias solicitadas:
- Aritmética
- Álgebra
- Matemáticas I y II
- Probabilidad y Estadística I, II, III y IV

## Estructura de Archivos
* `data_matematicas.py`: Contiene el banco de datos con las preguntas extraídas de los libros solicitados.
* `engine_matematicas.py`: Motor CENEVAL, que genera la composición estadística del examen (calculando tiempos, materias, ponderaciones y nivel) e integra el módulo de parseo de respuesta abierta usando `sympy`.
* `matematicas_app.py`: La UI de la aplicación en formato Streamlit.
* `seed_math_data.py`: Script utilizado inicialmente para generar el primer set de reactivos de `data_matematicas.py`.
* `MATEMATICAS_README.md`: Este archivo.

## Instalación de dependencias
El módulo introduce una dependencia opcional y robusta para la validación de problemas de desarrollo (verificación algebraica de respuestas numéricas o de expresiones):
```bash
pip install sympy
```

## Secciones en la Interfaz (UI)
El módulo "5. Competencias Matemáticas" añade:
1. **Práctica por Temas**: Reactivos clasificados, con revisión y retroalimentación inmediata, y la referencia bibliográfica oficial de la SEP / FCA-UNAM / Baldor / Conamat / etc.
2. **Simulador CENEVAL EGEL**: Prueba cronometrada con filtro selectivo de materias.
3. **Panel Administrativo**: Visualización del banco de reactivos (Contraseña por defecto: `admin123`).

## Ejecución
Puedes ejecutar la aplicación normal. En la barra lateral ahora verás la opción **"5. Competencias Matemáticas"**.
```bash
streamlit run app_main.py
```
O de manera completamente independiente:
```bash
streamlit run matematicas_app.py
```
