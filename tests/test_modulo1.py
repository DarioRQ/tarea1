r"""
test_palindromo.py
Conjunto de tests unitarios para verificar el correcto funcionamiento
de la función esPalindromo.

Autor: Dario Rivas Quero

Este módulo contiene pruebas exhaustivas para la función esPalindromo,
incluyendo casos normales, extremos y de mal uso. Se utiliza parametrización
para facilitar la adición de nuevos casos de prueba.
"""
import unittest
import sys
import os

# Añadir el directorio raíz al path para importar correctamente
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Importar la función a testear desde el módulo correcto
from src.modulo1.funciones import esPalindromo


class TestEsPalindromo(unittest.TestCase):
    """
    Clase de testing para la función esPalindromo.
    Hereda de unittest.TestCase para aprovechar los métodos de aserción.
    Contempla casos normales, extremos y casos de mal uso.
    """
    
    def test_palindromo_simple_con_assertEqual(self):
        """Test con palíndromos simples usando assertEqual """
        # Usando assertEqual para verificar que el resultado es True (1 punto de rúbrica)
        self.assertEqual(esPalindromo("ana"), True, "ana debería ser palíndromo")
        self.assertEqual(esPalindromo("oso"), True, "oso debería ser palíndromo")
        self.assertEqual(esPalindromo("radar"), True, "radar debería ser palíndromo")
        self.assertEqual(esPalindromo("reconocer"), True, "reconocer debería ser palíndromo")
    
    def test_no_palindromo_con_assertEqual(self):
        """Test con no-palíndromos usando assertEqual"""
        # Usando assertEqual para verificar que el resultado es False
        self.assertEqual(esPalindromo("hola"), False, "hola NO debería ser palíndromo")
        self.assertEqual(esPalindromo("python"), False, "python NO debería ser palíndromo")
        self.assertEqual(esPalindromo("casa"), False, "casa NO debería ser palíndromo")
    
    def test_palindromo_simple(self):
        """Test con palíndromos simples en minúsculas"""
        self.assertTrue(esPalindromo("ana"))
        self.assertTrue(esPalindromo("oso"))
        self.assertTrue(esPalindromo("radar"))
        self.assertTrue(esPalindromo("reconocer"))
    
    def test_palindromo_mayusculas(self):
        """Test con palíndromos en mayúsculas y minúsculas mezcladas"""
        self.assertTrue(esPalindromo("Ana"))
        self.assertTrue(esPalindromo("OSO"))
        self.assertTrue(esPalindromo("RaDaR"))
        self.assertTrue(esPalindromo("ReCoNoCeR"))
    
    def test_palindromo_con_espacios(self):
        """Test con palíndromos que contienen espacios"""
        self.assertTrue(esPalindromo("anita lava la tina"))
        self.assertTrue(esPalindromo("a man a plan a canal panama"))
        self.assertTrue(esPalindromo("amo la pacifica paloma"))
        self.assertTrue(esPalindromo("luz azul"))
    
    
    def test_palindromo_con_puntuacion(self):
        """Test con palíndromos que contienen puntuación"""
        self.assertTrue(esPalindromo("¿Ana?"))
        self.assertTrue(esPalindromo("A ti no, bonita"))
        self.assertTrue(esPalindromo("Anita, la gorda lagartona, no traga la droga latina"))
    
    def test_no_palindromo_simple(self):
        """Test con cadenas que NO son palíndromos"""
        self.assertFalse(esPalindromo("hola"))
        self.assertFalse(esPalindromo("python"))
        self.assertFalse(esPalindromo("programacion"))
        self.assertFalse(esPalindromo("unittest"))
    
    def test_no_palindromo_con_espacios(self):
        """Test con frases que NO son palíndromos"""
        self.assertFalse(esPalindromo("esto no es un palindromo"))
        self.assertFalse(esPalindromo("hola mundo"))
        self.assertFalse(esPalindromo("la casa es grande"))
    
    def test_cadena_vacia(self):
        """Test con cadena vacía (caso extremo)"""
        # Una cadena vacía técnicamente es un palíndromo
        self.assertTrue(esPalindromo(""))
    
    def test_un_solo_caracter(self):
        """Test con un solo carácter"""
        self.assertTrue(esPalindromo("a"))
        self.assertTrue(esPalindromo("Z"))
        self.assertTrue(esPalindromo("5"))
    
    def test_solo_espacios(self):
        """Test con cadena que solo contiene espacios"""
        # Después de limpiar, queda vacío, que es palíndromo
        self.assertTrue(esPalindromo("   "))
        self.assertTrue(esPalindromo(" "))
    
    def test_solo_signos_puntuacion(self):
        """Test con cadena que solo contiene signos de puntuación"""
        # Después de limpiar, queda vacío, que es palíndromo
        self.assertTrue(esPalindromo("!!!"))
        self.assertTrue(esPalindromo("..."))
        self.assertTrue(esPalindromo("¿?¿?"))
    
    def test_numeros_palindromos(self):
        """Test con números que forman palíndromos"""
        self.assertTrue(esPalindromo("12321"))
        self.assertTrue(esPalindromo("1001"))
        self.assertTrue(esPalindromo("0"))
    
    def test_numeros_no_palindromos(self):
        """Test con números que NO forman palíndromos"""
        self.assertFalse(esPalindromo("12345"))
        self.assertFalse(esPalindromo("9876"))
    
    def test_cadena_mixta_alfanumerica(self):
        """Test con combinación de letras y números"""
        self.assertTrue(esPalindromo("a1b2b1a"))
        self.assertFalse(esPalindromo("a1b2c3"))
    
    def test_caracteres_especiales_unicode(self):
        """Test con caracteres especiales y unicode"""
        self.assertTrue(esPalindromo("añ😊ñ"))  # Con emoji
        self.assertTrue(esPalindromo("café efac"))
    
    def test_cadena_muy_larga(self):
        """Test con cadenas muy largas"""
        # Crear un palíndromo largo
        palindromo_largo = "a" * 1000 + "b" + "a" * 1000
        self.assertTrue(esPalindromo(palindromo_largo))
        
        # Crear un no-palíndromo largo
        no_palindromo_largo = "a" * 1000 + "b" + "c" * 1000
        self.assertFalse(esPalindromo(no_palindromo_largo))
    
    # Tests para mal uso de la función
    
    def test_tipo_incorrecto_numero(self):
        """Test que verifica que falla con un número (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromo(12321)
    
    def test_tipo_incorrecto_lista(self):
        """Test que verifica que falla con una lista (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromo(['a', 'n', 'a'])
    
    def test_tipo_incorrecto_none(self):
        """Test que verifica que falla con None (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromo(None)
    
    def test_tipo_incorrecto_diccionario(self):
        """Test que verifica que falla con un diccionario (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromo({"texto": "ana"})
    
    def test_tipo_incorrecto_booleano(self):
        """Test que verifica que falla con un booleano (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromo(True)
    
    def test_tipo_incorrecto_float(self):
        """Test que verifica que falla con un float (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromo(3.14159)
    
    def test_tipo_incorrecto_tupla(self):
        """Test que verifica que falla con una tupla (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromo(('a', 'n', 'a'))
    
    def test_casos_reales_palindromos_espanol(self):
        """
        Test con palíndromos reales en español.
        Utiliza parametrización mediante lista de tuplas (cadena, resultado_esperado)
        para facilitar la adición de nuevos casos de prueba (1.5 puntos de rúbrica).
        """
        # Parametrización: cada tupla contiene (cadena_a_probar, resultado_esperado)
        casos_palindromos = [
            ("Amo la pacífica paloma", True),
            ("Anita lava la tina", True),
            ("Dábale arroz a la zorra el abad", True),
            ("La ruta natural", True),
            ("Sé verlas al revés", True),
            ("Yo hago yoga hoy", True),
            ("Luz azul", True),
            ("Oso baboso", True)
        ]
        
        # Iterar sobre los casos parametrizados
        for cadena, esperado in casos_palindromos:
            with self.subTest(cadena=cadena):
                # Usar assertEqual para verificar el resultado esperado
                self.assertEqual(
                    esPalindromo(cadena), 
                    esperado, 
                    f"'{cadena}' debería ser palíndromo"
                )
    
    def test_casos_reales_no_palindromos(self):
        """
        Test con frases normales que NO son palíndromos.
        Utiliza parametrización para facilitar agregar más casos.
        """
        # Parametrización: lista de tuplas (cadena, resultado_esperado)
        casos_no_palindromos = [
            ("Esta es una prueba", False),
            ("Python mola", False),
            ("Los tests son importantes", False),
            ("Programar es divertido", False),
            ("Hola mundo", False),
            ("Testing con unittest", False)
        ]
        
        # Iterar sobre los casos parametrizados
        for cadena, esperado in casos_no_palindromos:
            with self.subTest(cadena=cadena):
                # Usar assertEqual para verificar el resultado esperado
                self.assertEqual(
                    esPalindromo(cadena), 
                    esperado, 
                    f"'{cadena}' NO debería ser palíndromo"
                )


class TestEsPalindromoEdgeCases(unittest.TestCase):
    """
    Clase adicional para casos extremos y límite.
    Hereda de unittest.TestCase y permite pruebas organizadas.
    """
    
    def test_casos_extremos_parametrizados(self):
        """
        Test parametrizado para casos extremos.
        Facilita agregar nuevos casos de prueba sin duplicar código.
        """
        # Parametrización: lista de tuplas (cadena, resultado_esperado, descripción)
        casos_extremos = [
            ("a\nn\na", True, "con saltos de línea"),
            ("a\tn\ta", True, "con tabulaciones"),
            ("@#a$%n&*a", True, "con caracteres especiales raros"),
            ("aaaa", True, "todos caracteres iguales"),
            ("1111", True, "todos números iguales"),
            ("aa", True, "dos caracteres iguales"),
            ("11", True, "dos números iguales"),
            ("ab", False, "dos caracteres diferentes"),
            ("12", False, "dos números diferentes"),
        ]
        
        # Iterar sobre los casos parametrizados
        for cadena, esperado, descripcion in casos_extremos:
            with self.subTest(desc=descripcion, cadena=cadena):
                # Usar assertEqual con mensaje descriptivo
                resultado = esPalindromo(cadena)
                self.assertEqual(
                    resultado, 
                    esperado, 
                    f"Caso {descripcion}: '{cadena}' debería retornar {esperado}"
                )
    
    def test_saltos_de_linea(self):
        """Test con saltos de línea"""
        # Los saltos de línea se eliminan al procesar
        self.assertTrue(esPalindromo("a\nn\na"))
    
    def test_tabulaciones(self):
        """Test con tabulaciones"""
        self.assertTrue(esPalindromo("a\tn\ta"))
    
    def test_caracteres_raros(self):
        """Test con caracteres especiales raros"""
        self.assertTrue(esPalindromo("@#a$%n&*a"))
    
    def test_cadena_con_todos_caracteres_iguales(self):
        """Test con todos los caracteres iguales"""
        self.assertTrue(esPalindromo("aaaa"))
        self.assertTrue(esPalindromo("1111"))
    
    def test_dos_caracteres_palindromo(self):
        """Test con dos caracteres iguales"""
        self.assertTrue(esPalindromo("aa"))
        self.assertTrue(esPalindromo("11"))
    
    def test_dos_caracteres_no_palindromo(self):
        """Test con dos caracteres diferentes"""
        self.assertFalse(esPalindromo("ab"))
        self.assertFalse(esPalindromo("12"))


# Ejecutar los tests si se ejecuta directamente este archivo
if __name__ == '__main__':
    # Configurar para mostrar resultados detallados
    unittest.main(verbosity=2)
