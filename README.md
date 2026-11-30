# Proyecto Final: Analizador Léxico y Sintáctico

## Descripción

Este proyecto desarrolla dos componentes de un traductor para un
lenguaje de programación simplificado: un analizador léxico y un
analizador sintáctico. Ambos pueden ejecutarse por separado o desde un
programa principal llamado `traductor.py`, que integra las dos etapas.

El proyecto utiliza los tokens, la gramática y la tabla de análisis
LR(1) proporcionados por el profesor.

## Objetivo

Leer un archivo de código fuente, identificar sus componentes léxicos y
comprobar que su estructura cumpla con las reglas gramaticales definidas
para el lenguaje.

## Tecnologías y herramientas

-   Python.
-   Visual Studio Code.
-   `openpyxl`, para leer la tabla LR(1) almacenada en Excel.
-   Archivo `.inf`, que contiene las producciones de la gramática.
-   Archivo `.xlsx`, que contiene la tabla de análisis LR(1).

## Estructura del proyecto

``` text
Practica Final/
├── traductor.py
├── analizador_lexico.py
├── analizador_sintactico.py
├── compilador(1).inf
├── compilador(1).xlsx
├── prueba.txt
├── error_lexico.txt
├── error_sintactico.txt
└── README.md
```

## Componentes del proyecto

### 1. Analizador léxico

El analizador léxico lee el código fuente y lo convierte en una
secuencia de tokens. Reconoce identificadores, números enteros y reales,
cadenas, palabras reservadas, operadores y símbolos de puntuación.

Cada token contiene información sobre su tipo, lexema, línea y columna.
Si encuentra un carácter no permitido o un formato de token inválido,
informa el error y su ubicación.

### 2. Analizador sintáctico

El analizador sintáctico recibe los tokens producidos por el analizador
léxico y comprueba que estén organizados de acuerdo con las producciones
gramaticales del lenguaje.

Para realizar el análisis utiliza: - La gramática del archivo
`compilador(1).inf`. - La tabla LR(1) del archivo
`compilador(1).xlsx`. - Una pila de estados para realizar
desplazamientos y reducciones.

Cuando encuentra una estructura incorrecta, informa la línea, columna,
símbolo inesperado y los símbolos que esperaba encontrar.

### 3. Programa principal: `traductor.py`

El archivo `traductor.py` integra ambos analizadores y permite ejecutar
el proceso desde un solo programa.

El proceso se realiza en este orden:

1.  Solicita la ruta del archivo de código fuente.
2.  Ejecuta el analizador léxico.
3.  Muestra los tokens encontrados.
4.  Carga la gramática y la tabla LR(1).
5.  Ejecuta el analizador sintáctico.
6.  Informa si el programa cumple con la gramática o muestra el error
    detectado.

Si ocurre un error léxico, el proceso se detiene y no continúa con el
análisis sintáctico.

## Requisitos e instalación

Se necesita tener Python instalado.

El analizador sintáctico utiliza la biblioteca `openpyxl`. Para
instalarla, ejecuta:

``` bash
py -m pip install openpyxl
```

## Cómo ejecutar el proyecto

Coloca los archivos Python, el archivo `.inf` y el archivo `.xlsx` en la
misma carpeta.

### Opción 1: ejecutar los analizadores por separado

Analizador léxico:

``` bash
py analizador_lexico.py
```

Analizador sintáctico:

``` bash
py analizador_sintactico.py
```

### Opción 2: ejecutar ambos analizadores desde el programa principal

Ejecuta:

``` bash
py traductor.py
```

El programa solicitará las siguientes rutas:

1.  Archivo `.txt` con el código fuente.
2.  Archivo `compilador(1).xlsx` con la tabla LR(1).
3.  Archivo `compilador(1).inf` con la gramática.

Si todos los archivos están en la misma carpeta, puedes escribir sus
nombres:

``` text
prueba.txt
compilador(1).xlsx
compilador(1).inf
```

## Pruebas realizadas

Se realizaron pruebas con entradas correctas e incorrectas para
comprobar el funcionamiento de los analizadores y su integración.

  -----------------------------------------------------------------------
  Caso de prueba                      Resultado observado
  ----------------------------------- -----------------------------------
  Código fuente correcto              El análisis léxico termina y el
                                      sintáctico acepta el programa.

  Carácter no permitido `@`           El analizador léxico informa el
                                      carácter y su ubicación.

  Falta de punto y coma               El analizador sintáctico detecta el
                                      símbolo inesperado.

  Falta de paréntesis                 El analizador sintáctico detecta la
                                      estructura incorrecta.

  Falta de llave                      El analizador sintáctico detecta
                                      que la entrada terminó antes de
                                      completar la estructura.
  -----------------------------------------------------------------------

### Ejemplo de error léxico

``` text
Error lexico en linea 3, columna 15:
caracter no permitido '@'

El analisis lexico no pudo completarse.
```

### Ejemplo de entrada aceptada

``` text
ANALISIS COMPLETADO
El programa es sintacticamente correcto.
```

## Manejo de errores

-   **Errores léxicos:** se detectan caracteres no permitidos o formatos
    inválidos durante la generación de tokens. Se informa la línea y
    columna del problema.
-   **Errores sintácticos:** se detectan cuando la secuencia de tokens
    no puede ser aceptada por la tabla LR(1). Se informa el símbolo
    inesperado y los símbolos esperados.

## Alcance del proyecto

El proyecto comprende el análisis léxico y el análisis sintáctico del
lenguaje simplificado asignado. No incluye análisis semántico ni
generación de código, ya que no forman parte de la fase solicitada.

## Conclusión

Se implementaron un analizador léxico y un analizador sintáctico, además
de un programa principal que permite ejecutarlos de manera integrada.
Las pruebas realizadas permitieron comprobar que el sistema reconoce
entradas válidas y reporta errores léxicos y sintácticos, indicando su
ubicación cuando corresponde.

Con este proyecto se puso en práctica el proceso de reconocimiento de
tokens y la validación de la estructura gramatical de un programa
durante las primeras etapas de un traductor.
