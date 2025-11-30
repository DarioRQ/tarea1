r"""
charfun.py
Programa que determina si una cadena proporcionada por el
usuario es palíndroma. Para ello se preguntará por teclado al
usuario tantas veces como quiera hasta que escriba la palabra
salir.
Ultima Modificación. 21/11/2024
Autor: Gregorio Coronado Morón
Alumno: Dario Rivas Quero
Dependencias: src.modulo1.funciones

Estructura:
    - Importa la función esPalindromo desde el módulo funciones
    - Función main() que ejecuta el bucle interactivo
    - Bloque if __name__ == "__main__" para ejecución directa
"""
# Importar la función esPalindromo desde el módulo correcto
from src.modulo1.funciones import esPalindromo


def main():
    """
    Función principal que ejecuta el programa interactivo
    para verificar si las cadenas ingresadas son palíndromos.
    
    Comportamiento:
        - Solicita al usuario ingresar frases
        - Verifica si cada frase es un palíndromo
        - Continúa hasta que el usuario escriba 'salir'
        - Maneja errores de tipo mediante try-except
    
    Returns:
        None
    """
    print("=== Verificador de Palíndromos ===")
    print("Escribe 'salir' para terminar el programa.\n")
    
    while True:
        # Solicitar entrada al usuario
        frase = input("Introduce una frase: ")
        
        # Verificar si el usuario quiere salir
        if frase.lower() == "salir":
            print("\nPrograma finalizado. ¡Hasta pronto!")
            break
        
        # Comprobar si es palíndromo con manejo de errores
        try:
            if esPalindromo(frase):
                print("✓ La frase ES palíndroma.\n")
            else:
                print("✗ La frase NO es palíndroma.\n")
        except TypeError as e:
            # Capturar errores de tipo (por si acaso)
            print(f"Error: {e}\n")


# Punto de entrada del programa
if __name__ == "__main__":
    main()