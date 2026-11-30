# ANALIZADOR SINTACTICO

import re
from openpyxl import load_workbook
from analizador_lexico import AnalizadorLexico

# 1. CARGAR LA GRAMATICA DEL ARCHIVO .INF

def cargar_gramatica(ruta_inf):
    producciones = {}

    with open(ruta_inf, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()

            # Buscar lineas con formato Rnumero <NoTerminal> ::= ...
            coincidencia = re.match(
                r"R(\d+)\s+(<[^>]+>)\s*::=\s*(.*)",
                linea
            )

            if coincidencia:
                numero = int(coincidencia.group(1))
                lado_izquierdo = coincidencia.group(2)
                lado_derecho = coincidencia.group(3).strip()

                # La produccion vacia se representa con \e
                if lado_derecho == r"\e":
                    elementos = []
                else:
                    elementos = re.findall(
                        r"<[^>]+>|[^\s]+",
                        lado_derecho
                    )

                producciones[numero] = (
                    lado_izquierdo[1:-1],
                    elementos
                )

    if not producciones:
        raise Exception("No se encontraron producciones en el archivo .inf.")

    return producciones


# 2. CARGAR LA TABLA LR(1) DEL ARCHIVO EXCEL

def cargar_tabla(ruta_excel):
    libro = load_workbook(ruta_excel, data_only=True)
    hoja = libro.active

    # La fila 2 contiene los nombres de las columnas.
    encabezados = [
        hoja.cell(row=2, column=columna).value
        for columna in range(2, hoja.max_column + 1)
    ]

    # Los primeros 24 encabezados son los terminales.
    terminales = encabezados[:24]

    # Los siguientes encabezados son los no terminales.
    no_terminales = encabezados[24:]

    tabla = {}

    # Los estados comienzan en la fila 3.
    for fila in range(3, hoja.max_row + 1):
        estado = hoja.cell(row=fila, column=1).value

        if estado is None:
            continue

        acciones = {}
        transiciones = {}

        # Columnas B a Y: acciones para los terminales.
        for indice, simbolo in enumerate(terminales):
            valor = hoja.cell(row=fila, column=indice + 2).value

            if valor is not None:
                acciones[str(simbolo)] = str(valor).strip()

        # Columnas Z en adelante: transiciones GOTO.
        for indice, simbolo in enumerate(no_terminales):
            columna = 26 + indice
            valor = hoja.cell(row=fila, column=columna).value

            if valor is not None:
                transiciones[str(simbolo)] = int(valor)

        tabla[int(estado)] = {
            "acciones": acciones,
            "transiciones": transiciones
        }

    return tabla, terminales

# 3. ANALIZADOR SINTACTICO LR

class AnalizadorSintactico:

    def __init__(self, tokens, tabla, terminales, producciones):
        self.tokens = tokens
        self.tabla = tabla
        self.terminales = terminales
        self.producciones = producciones

    def analizar(self):

        # Pila de estados. Siempre comienza en el estado 0.
        pila = [0]

        # Posicion del token que se esta revisando.
        posicion = 0

        # Evita que un error en la tabla provoque un ciclo infinito.
        pasos = 0
        maximo_pasos = 100000

        while posicion < len(self.tokens):

            pasos += 1

            if pasos > maximo_pasos:
                raise Exception(
                    "El analisis se detuvo porque se alcanzo el limite de pasos."
                )

            estado = pila[-1]
            token = self.tokens[posicion]

            # El tipo numerico del token corresponde a su columna.
            if token.tipo < 0 or token.tipo >= len(self.terminales):
                raise Exception(
                    f"Tipo de token desconocido: {token.tipo}"
                )

            simbolo = self.terminales[token.tipo]

            # Buscar la accion en la tabla LR.
            acciones = self.tabla[estado]["acciones"]
            accion = acciones.get(simbolo)

            if accion is None:
                esperados = [
                    nombre
                    for nombre in self.terminales
                    if nombre in acciones
                ]

                if esperados:
                    texto_esperados = ", ".join(esperados)
                else:
                    texto_esperados = "ningun simbolo"

                raise Exception(
                    f"Error sintactico en linea {token.linea}, "
                    f"columna {token.columna}: se encontro "
                    f"'{token.lexema}' y no se esperaba.\n"
                    f"Estado actual: {estado}.\n"
                    f"Se esperaba: {texto_esperados}."
                )

            # DESPLAZAMIENTO: dN
            
            if accion.startswith("d"):
                nuevo_estado = int(accion[1:])

                pila.append(nuevo_estado)
                posicion += 1

            
            # REDUCCION: rN
            
            elif accion.startswith("r"):

                numero = int(accion[1:])

                # r0 significa que la cadena fue aceptada.
                if numero == 0:
                    return True

                if numero not in self.producciones:
                    raise Exception(
                        f"La tabla solicita la produccion R{numero}, "
                        "pero no existe en el archivo .inf."
                    )

                lado_izquierdo, lado_derecho = self.producciones[numero]

                # Quitar de la pila tantos estados como simbolos
                # tenga el lado derecho de la produccion.
                cantidad = len(lado_derecho)

                if cantidad > len(pila) - 1:
                    raise Exception(
                        f"Error en la reduccion R{numero}: "
                        "la pila no contiene suficientes elementos."
                    )

                if cantidad > 0:
                    del pila[-cantidad:]

                # Buscar el GOTO usando el no terminal reducido.
                estado_anterior = pila[-1]
                transiciones = self.tabla[estado_anterior]["transiciones"]
                siguiente_estado = transiciones.get(lado_izquierdo)

                if siguiente_estado is None:
                    raise Exception(
                        f"No existe una transicion GOTO para "
                        f"'{lado_izquierdo}' desde el estado "
                        f"{estado_anterior}."
                    )

                pila.append(siguiente_estado)

            else:
                raise Exception(
                    f"Accion desconocida '{accion}' en el estado {estado}."
                )

        raise Exception(
            "La entrada termino sin que la tabla LR aceptara el programa."
        )

# 4. PROGRAMA PRINCIPAL

def main():

    print("========================================")
    print("       ANALIZADOR SINTACTICO")
    print("========================================")

    ruta_codigo = input("\nEscribe la ruta del archivo .txt: ")
    ruta_excel = input("Escribe la ruta de compilador(1).xlsx: ")
    ruta_inf = input("Escribe la ruta de compilador(1).inf: ")

    try:
        # Leer el codigo fuente.
        with open(ruta_codigo, "r", encoding="utf-8") as archivo:
            codigo = archivo.read()

        # Primero se ejecuta el analizador lexico.
        analizador_lexico = AnalizadorLexico(codigo)
        tokens = analizador_lexico.analizar()

        # Cargar la tabla y las producciones del profesor.
        tabla, terminales = cargar_tabla(ruta_excel)
        producciones = cargar_gramatica(ruta_inf)

        # Ejecutar el analisis sintactico.
        analizador = AnalizadorSintactico(
            tokens,
            tabla,
            terminales,
            producciones
        )

        if analizador.analizar():
            print("\n========================================")
            print(" ANALISIS SINTACTICO COMPLETADO")
            print(" El programa es sintacticamente correcto.")
            print("========================================")

    except FileNotFoundError:
        print("\nError: No se encontro uno de los archivos indicados.")

    except Exception as error:
        print("\n", error)
        print("\nEl analisis no pudo completarse correctamente.")

# 5. EJECUCION

if __name__ == "__main__":
    main()
