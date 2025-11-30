r"""
funciones.py
Módulo con funciones auxiliares para procesamiento de cadenas de texto.

Este módulo contiene la función esPalindromo que determina si una cadena
es un palíndromo, ignorando espacios, mayúsculas, tildes y caracteres especiales.

Autor: Dario Rivas Quero
"""
import unicodedata


def esPalindromo(cadena):
    """
    Función que verifica si una cadena es palíndroma.
a    
    Un palíndromo es una palabra o frase que se lee igual de izquierda a derecha
    que de derecha a izquierda, ignorando espacios, puntuación, mayúsculas y tildes.

    Args:
        cadena (str): Cadena de texto a verificar. Debe ser de tipo string.
        
    Returns:
        bool: True si la cadena es palíndroma, False en caso contrario.
        
    Raises:
        TypeError: Si el argumento no es una cadena de texto (str).
        
    Algoritmo:
        1. Valida que el argumento sea un string
        2. Convierte la cadena a minúsculas
        3. Filtra solo caracteres alfanuméricos (letras y números)
        4. Compara la cadena limpia con su reverso usando slicing [::-1]
    """
    # Validar que el argumento sea una cadena de texto
    if not isinstance(cadena, str):
        raise TypeError(f"Se esperaba un string, se recibió {type(cadena).__name__}")
    
    # Convertir la cadena a minúsculas y eliminar caracteres no alfanuméricos
    # Se usa list comprehension para filtrar solo letras y números
    cadena_limpia = ''.join(char.lower() for char in cadena if char.isalnum())
    
    # Comparar la cadena limpia con su reverso usando slicing
    # [::-1] invierte la cadena
    return cadena_limpia == cadena_limpia[::-1]


def esPalindromoMejorado(cadena):
    """
    Función mejorada que verifica si una cadena es palíndroma.
    
    Esta versión maneja correctamente tildes, acentos y caracteres Unicode
    mediante normalización NFD (Canonical Decomposition).
    
    Un palíndromo es una palabra o frase que se lee igual de izquierda a derecha
    que de derecha a izquierda, ignorando espacios, puntuación, mayúsculas y tildes.
    
    Args:
        cadena (str): Cadena de texto a verificar. Debe ser de tipo string.
        
    Returns:
        bool: True si la cadena es palíndroma, False en caso contrario.
        
    Raises:
        TypeError: Si el argumento no es una cadena de texto (str).
        
    Algoritmo:
        1. Valida que el argumento sea un string
        2. Normaliza la cadena usando NFD para descomponer tildes
        3. Elimina marcas diacríticas (tildes, acentos)
        4. Convierte a minúsculas
        5. Filtra solo caracteres alfanuméricos
        6. Compara la cadena limpia con su reverso
    """
    # Validar que el argumento sea una cadena de texto
    if not isinstance(cadena, str):
        raise TypeError(f"Se esperaba un string, se recibió {type(cadena).__name__}")
    
    # Normalizar la cadena para eliminar tildes y acentos
    # Descompone caracteres: á → a + ´
    # Luego filtramos solo caracteres que NO sean marcas diacríticas
    cadena_normalizada = ''.join(
        char for char in unicodedata.normalize('NFD', cadena)
        if unicodedata.category(char) != 'Mn'  # Mn = Nonspacing Mark (tildes, acentos)
    )
    
    # Convertir a minúsculas y filtrar solo caracteres alfanuméricos
    cadena_limpia = ''.join(
        char.lower() for char in cadena_normalizada 
        if char.isalnum()
    )
    
    # Comparar la cadena limpia con su reverso
    return cadena_limpia == cadena_limpia[::-1]

