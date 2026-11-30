# PROYECTO FINAL: TRADUCTOR

from analizador_lexico import AnalizadorLexico
from analizador_sintactico import (
    cargar_tabla,
    cargar_gramatica,
    AnalizadorSintactico
)


def main():

    print("========================================")
    print("       TRADUCTOR: ANALISIS")
    print("========================================")

    # Solicitar los archivos necesarios.
    ruta_codigo = input("\nEscribe la ruta del archivo .txt: ")
    ruta_excel = input("Escribe la ruta de compilador(1).xlsx: ")
    ruta_inf = input("Escribe la ruta de compilador(1).inf: ")

    try:

        # 1. LEER EL CODIGO FUENTE

        with open(ruta_codigo, "r", encoding="utf-8") as archivo:
            codigo = archivo.read()

        # 2. EJECUTAR EL ANALIZADOR LEXICO

        print("\n========================================")
        print("       ANALISIS LEXICO")
        print("========================================")

        analizador_lexico = AnalizadorLexico(codigo)
        tokens = analizador_lexico.analizar()

        print("\nAnalisis lexico completado.")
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

        # 3. CARGAR LA GRAMATICA Y LA TABLA LR(1)

        tabla, terminales = cargar_tabla(ruta_excel)
        producciones = cargar_gramatica(ruta_inf)

        # 4. EJECUTAR EL ANALIZADOR SINTACTICO
        

        print("\n========================================")
        print("       ANALISIS SINTACTICO")
        print("========================================")

        analizador_sintactico = AnalizadorSintactico(
            tokens,
            tabla,
            terminales,
            producciones
        )

        if analizador_sintactico.analizar():

            print("\n========================================")
            print("       ANALISIS COMPLETADO")
            print(" El programa es sintacticamente correcto.")
            print("========================================")

    except FileNotFoundError:
        print("\nError: No se encontro uno de los archivos indicados.")

    except Exception as error:
        print("\n", error)
        print("\nEl proceso no pudo completarse correctamente.")

# EJECUCION DEL PROGRAMA PRINCIPAL

if __name__ == "__main__":
    main()
