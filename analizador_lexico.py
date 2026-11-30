# ANALIZADOR LEXICO

# 1. TABLA DE TOKENS

# Palabras reservadas y tipos de datos
PALABRAS_RESERVADAS = {
    "int": 4,
    "float": 4,
    "void": 4,
    "if": 19,
    "while": 20,
    "return": 21,
    "else": 22
}

# Operadores y sus valores numericos
OPERADORES = {
    "+": 5,
    "-": 5,
    "*": 6,
    "/": 6,
    "<": 7,
    ">": 7,
    "<=": 7,
    ">=": 7,
    "||": 8,
    "&&": 9,
    "!": 10,
    "==": 11,
    "!=": 11,
    "=": 18
}

# Delimitadores y simbolos
SIMBOLOS = {
    ";": 12,
    ",": 13,
    "(": 14,
    ")": 15,
    "{": 16,
    "}": 17
}

# 2. CLASE TOKEN

class Token:

    def __init__(self, tipo, lexema, linea, columna):
        self.tipo = tipo
        self.lexema = lexema
        self.linea = linea
        self.columna = columna

    # Muestra la informacion del token
    def __str__(self):
        return (
            f"{self.tipo:<8} "
            f"{self.lexema:<18} "
            f"{self.linea:<8} "
            f"{self.columna}"
        )


# 3. CLASE ANALIZADOR LEXICO

class AnalizadorLexico:

    def __init__(self, codigo):

        self.codigo = codigo
        self.posicion = 0
        self.linea = 1
        self.columna = 1
        self.tokens = []

    # Obtiene el caracter actual
    def actual(self):

        if self.posicion < len(self.codigo):
            return self.codigo[self.posicion]

        return None

    # Avanza al siguiente caracter
    def avanzar(self):

        caracter = self.codigo[self.posicion]
        self.posicion += 1

        if caracter == "\n":
            self.linea += 1
            self.columna = 1
        else:
            self.columna += 1

        return caracter

    # Guarda un nuevo token
    def agregar_token(self, tipo, lexema, linea, columna):

        token = Token(tipo, lexema, linea, columna)
        self.tokens.append(token)

    # ANALISIS DEL CODIGO FUENTE

    def analizar(self):

        while self.actual() is not None:

            caracter = self.actual()

            # Ignorar espacios y saltos de linea
            if caracter.isspace():
                self.avanzar()
                continue

            linea_actual = self.linea
            columna_actual = self.columna

            # IDENTIFICADORES Y PALABRAS RESERVADAS
            
            if caracter.isascii() and caracter.isalpha():

                palabra = ""

                while self.actual() is not None:

                    c = self.actual()

                    if c.isascii() and c.isalnum():
                        palabra += self.avanzar()
                    else:
                        break

                # Comprobar si es palabra reservada
                if palabra in PALABRAS_RESERVADAS:

                    tipo = PALABRAS_RESERVADAS[palabra]

                else:

                    tipo = 0

                self.agregar_token(
                    tipo,
                    palabra,
                    linea_actual,
                    columna_actual
                )

                continue

            
            # NUMEROS ENTEROS Y REALES

            if caracter.isascii() and caracter.isdigit():

                numero = ""

                # Leer parte entera
                while self.actual() is not None:

                    c = self.actual()

                    if c.isascii() and c.isdigit():
                        numero += self.avanzar()
                    else:
                        break

                # Comprobar si existe punto decimal
                if self.actual() == ".":

                    numero += self.avanzar()

                    # Verificar que existan digitos despues del punto
                    if self.actual() is None or not (
                        self.actual().isascii()
                        and self.actual().isdigit()
                    ):

                        raise Exception(
                            f"Error lexico en linea {linea_actual}, "
                            f"columna {columna_actual}: "
                            f"numero real incorrecto '{numero}'"
                        )

                    # Leer parte decimal
                    while self.actual() is not None:

                        c = self.actual()

                        if c.isascii() and c.isdigit():
                            numero += self.avanzar()
                        else:
                            break

                    self.agregar_token(
                        2,
                        numero,
                        linea_actual,
                        columna_actual
                    )

                else:

                    self.agregar_token(
                        1,
                        numero,
                        linea_actual,
                        columna_actual
                    )

                continue

            # CADENAS DE TEXTO
            
            if caracter == '"':

                self.avanzar()

                cadena = ""
                cerrada = False

                while self.actual() is not None:

                    if self.actual() == '"':
                        self.avanzar()
                        cerrada = True
                        break

                    if self.actual() == "\n":
                        break

                    cadena += self.avanzar()

                if not cerrada:

                    raise Exception(
                        f"Error lexico en linea {linea_actual}: "
                        "cadena de texto sin cerrar"
                    )

                self.agregar_token(
                    3,
                    '"' + cadena + '"',
                    linea_actual,
                    columna_actual
                )

                continue

            # OPERADORES DE DOS CARACTERES

            dos_caracteres = ""

            if self.posicion + 1 < len(self.codigo):

                dos_caracteres = self.codigo[
                    self.posicion:self.posicion + 2
                ]

            if dos_caracteres in ["<=", ">=", "==", "!=", "&&", "||"]:

                self.avanzar()
                self.avanzar()

                self.agregar_token(
                    OPERADORES[dos_caracteres],
                    dos_caracteres,
                    linea_actual,
                    columna_actual
                )

                continue

            # OPERADORES DE UN CARACTER

            if caracter in OPERADORES:

                self.avanzar()

                self.agregar_token(
                    OPERADORES[caracter],
                    caracter,
                    linea_actual,
                    columna_actual
                )

                continue

            # SIMBOLOS Y DELIMITADORES

            if caracter in SIMBOLOS:

                self.avanzar()

                self.agregar_token(
                    SIMBOLOS[caracter],
                    caracter,
                    linea_actual,
                    columna_actual
                )

                continue

            # FIN DE ENTRADA

            if caracter == "$":

                self.avanzar()

                # No debe existir codigo despues del simbolo $
                while self.actual() is not None:

                    if not self.actual().isspace():

                        raise Exception(
                            f"Error lexico en linea {self.linea}: "
                            "existe codigo despues del simbolo '$'"
                        )

                    self.avanzar()

                self.agregar_token(
                    23,
                    "$",
                    linea_actual,
                    columna_actual
                )

                return self.tokens

            # ERROR LEXICO

            raise Exception(
                f"Error lexico en linea {linea_actual}, "
                f"columna {columna_actual}: "
                f"caracter no permitido '{caracter}'"
            )

        # Si no se escribio $, lo agregamos automaticamente
        self.agregar_token(
            23,
            "$",
            self.linea,
            self.columna
        )

        return self.tokens

# 4. PROGRAMA PRINCIPAL

def main():

    print("========================================")
    print("       ANALIZADOR LEXICO")
    print("========================================")

    ruta = input("\nEscribe la ruta del archivo .txt: ")

    try:

        # Leer archivo de codigo fuente
        with open(ruta, "r", encoding="utf-8") as archivo:

            codigo = archivo.read()

        # Crear el analizador
        analizador = AnalizadorLexico(codigo)

        # Ejecutar el analisis
        tokens = analizador.analizar()

        # Mostrar resultados
        print("\n========== TOKENS ENCONTRADOS ==========\n")

        print(
            f"{'TIPO':<8} "
            f"{'LEXEMA':<18} "
            f"{'LINEA':<8} "
            f"COLUMNA"
        )

        print("-" * 55)

        for token in tokens:
            print(token)

        print("\n========================================")
        print(" ANALISIS LEXICO COMPLETADO CORRECTAMENTE")
        print("========================================")

    except FileNotFoundError:

        print("\nError: No se encontro el archivo indicado.")

    except Exception as error:

        print("\n", error)
        print("\nEl analisis lexico no pudo completarse.")

# 5. EJECUCION

if __name__ == "__main__":
    main()
