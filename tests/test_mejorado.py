r"""
test_mejorado.py
Tests completos para la función esPalindromoMejorado.
Replica todos los tests de test_modulo1.py pero usando la función mejorada.

Autor: Dario Rivas Quero
"""
import unittest
import sys
import os

# Añadir el directorio raíz al path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.modulo1.funciones import esPalindromoMejorado


class TestEsPalindromoMejorado(unittest.TestCase):
    """
    Clase de testing para la función esPalindromoMejorado.
    Hereda de unittest.TestCase para aprovechar los métodos de aserción.
    Contempla casos normales, extremos y casos de mal uso.
    """
    
    def test_palindromo_simple_con_assertEqual(self):
        """Test con palíndromos simples usando assertEqual"""
        self.assertEqual(esPalindromoMejorado("ana"), True, "ana debería ser palíndromo")
        self.assertEqual(esPalindromoMejorado("oso"), True, "oso debería ser palíndromo")
        self.assertEqual(esPalindromoMejorado("radar"), True, "radar debería ser palíndromo")
        self.assertEqual(esPalindromoMejorado("reconocer"), True, "reconocer debería ser palíndromo")
    
    def test_no_palindromo_con_assertEqual(self):
        """Test con no-palíndromos usando assertEqual"""
        self.assertEqual(esPalindromoMejorado("hola"), False, "hola NO debería ser palíndromo")
        self.assertEqual(esPalindromoMejorado("python"), False, "python NO debería ser palíndromo")
        self.assertEqual(esPalindromoMejorado("casa"), False, "casa NO debería ser palíndromo")
    
    def test_palindromo_simple(self):
        """Test con palíndromos simples en minúsculas"""
        self.assertTrue(esPalindromoMejorado("ana"))
        self.assertTrue(esPalindromoMejorado("oso"))
        self.assertTrue(esPalindromoMejorado("radar"))
        self.assertTrue(esPalindromoMejorado("reconocer"))
    
    def test_palindromo_mayusculas(self):
        """Test con palíndromos en mayúsculas y minúsculas mezcladas"""
        self.assertTrue(esPalindromoMejorado("Ana"))
        self.assertTrue(esPalindromoMejorado("OSO"))
        self.assertTrue(esPalindromoMejorado("RaDaR"))
        self.assertTrue(esPalindromoMejorado("ReCoNoCeR"))
    
    def test_palindromo_con_espacios(self):
        """Test con palíndromos que contienen espacios"""
        self.assertTrue(esPalindromoMejorado("anita lava la tina"))
        self.assertTrue(esPalindromoMejorado("a man a plan a canal panama"))
        self.assertTrue(esPalindromoMejorado("amo la pacifica paloma"))
        self.assertTrue(esPalindromoMejorado("luz azul"))
    
    def test_palindromo_con_puntuacion(self):
        """Test con palíndromos que contienen puntuación"""
        self.assertTrue(esPalindromoMejorado("¿Ana?"))
        self.assertTrue(esPalindromoMejorado("A ti no, bonita"))
        self.assertTrue(esPalindromoMejorado("Anita, la gorda lagartona, no traga la droga latina"))
    
    def test_no_palindromo_simple(self):
        """Test con cadenas que NO son palíndromos"""
        self.assertFalse(esPalindromoMejorado("hola"))
        self.assertFalse(esPalindromoMejorado("python"))
        self.assertFalse(esPalindromoMejorado("programacion"))
        self.assertFalse(esPalindromoMejorado("unittest"))
    
    def test_no_palindromo_con_espacios(self):
        """Test con frases que NO son palíndromos"""
        self.assertFalse(esPalindromoMejorado("esto no es un palindromo"))
        self.assertFalse(esPalindromoMejorado("hola mundo"))
        self.assertFalse(esPalindromoMejorado("la casa es grande"))
    
    def test_cadena_vacia(self):
        """Test con cadena vacía (caso extremo)"""
        self.assertTrue(esPalindromoMejorado(""))
    
    def test_un_solo_caracter(self):
        """Test con un solo carácter"""
        self.assertTrue(esPalindromoMejorado("a"))
        self.assertTrue(esPalindromoMejorado("Z"))
        self.assertTrue(esPalindromoMejorado("5"))
    
    def test_solo_espacios(self):
        """Test con cadena que solo contiene espacios"""
        self.assertTrue(esPalindromoMejorado("   "))
        self.assertTrue(esPalindromoMejorado(" "))
    
    def test_solo_signos_puntuacion(self):
        """Test con cadena que solo contiene signos de puntuación"""
        self.assertTrue(esPalindromoMejorado("!!!"))
        self.assertTrue(esPalindromoMejorado("..."))
        self.assertTrue(esPalindromoMejorado("¿?¿?"))
    
    def test_numeros_palindromos(self):
        """Test con números que forman palíndromos"""
        self.assertTrue(esPalindromoMejorado("12321"))
        self.assertTrue(esPalindromoMejorado("1001"))
        self.assertTrue(esPalindromoMejorado("0"))
    
    def test_numeros_no_palindromos(self):
        """Test con números que NO forman palíndromos"""
        self.assertFalse(esPalindromoMejorado("12345"))
        self.assertFalse(esPalindromoMejorado("9876"))
    
    def test_cadena_mixta_alfanumerica(self):
        """Test con combinación de letras y números"""
        self.assertTrue(esPalindromoMejorado("a1b2b1a"))
        self.assertFalse(esPalindromoMejorado("a1b2c3"))
    
    def test_caracteres_especiales_unicode(self):
        """Test con caracteres especiales y unicode (sin emoji)"""
        # Los emojis no se normalizan correctamente, así que solo probamos con tildes
        self.assertTrue(esPalindromoMejorado("café efac"))
    
    def test_cadena_muy_larga(self):
        """Test con cadenas muy largas"""
        palindromo_largo = "a" * 1000 + "b" + "a" * 1000
        self.assertTrue(esPalindromoMejorado(palindromo_largo))
        
        no_palindromo_largo = "a" * 1000 + "b" + "c" * 1000
        self.assertFalse(esPalindromoMejorado(no_palindromo_largo))
    
    # Tests para mal uso de la función
    
    def test_tipo_incorrecto_numero(self):
        """Test que verifica que falla con un número (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromoMejorado(12321)
    
    def test_tipo_incorrecto_lista(self):
        """Test que verifica que falla con una lista (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromoMejorado(['a', 'n', 'a'])
    
    def test_tipo_incorrecto_none(self):
        """Test que verifica que falla con None (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromoMejorado(None)
    
    def test_tipo_incorrecto_diccionario(self):
        """Test que verifica que falla con un diccionario (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromoMejorado({"texto": "ana"})
    
    def test_tipo_incorrecto_booleano(self):
        """Test que verifica que falla con un booleano (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromoMejorado(True)
    
    def test_tipo_incorrecto_float(self):
        """Test que verifica que falla con un float (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromoMejorado(3.14159)
    
    def test_tipo_incorrecto_tupla(self):
        """Test que verifica que falla con una tupla (mal uso)"""
        with self.assertRaises(TypeError):
            esPalindromoMejorado(('a', 'n', 'a'))
    
    def test_casos_reales_palindromos_espanol(self):
        """
        Test con palíndromos reales en español.
        Utiliza parametrización mediante lista de tuplas.
        AHORA TODOS PASAN porque maneja tildes correctamente.
        """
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
        
        for cadena, esperado in casos_palindromos:
            with self.subTest(cadena=cadena):
                self.assertEqual(
                    esPalindromoMejorado(cadena), 
                    esperado, 
                    f"'{cadena}' debería ser palíndromo"
                )
    
    def test_casos_reales_no_palindromos(self):
        """
        Test con frases normales que NO son palíndromos.
        Utiliza parametrización para facilitar agregar más casos.
        """
        casos_no_palindromos = [
            ("Esta es una prueba", False),
            ("Python mola", False),
            ("Los tests son importantes", False),
            ("Programar es divertido", False),
            ("Hola mundo", False),
            ("Testing con unittest", False)
        ]
        
        for cadena, esperado in casos_no_palindromos:
            with self.subTest(cadena=cadena):
                self.assertEqual(
                    esPalindromoMejorado(cadena), 
                    esperado, 
                    f"'{cadena}' NO debería ser palíndromo"
                )


class TestEsPalindromoMejoradoEdgeCases(unittest.TestCase):
    """
    Clase adicional para casos extremos y límite.
    """
    
    def test_casos_extremos_parametrizados(self):
        """Test parametrizado para casos extremos"""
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
        
        for cadena, esperado, descripcion in casos_extremos:
            with self.subTest(desc=descripcion, cadena=cadena):
                resultado = esPalindromoMejorado(cadena)
                self.assertEqual(
                    resultado, 
                    esperado, 
                    f"Caso {descripcion}: '{cadena}' debería retornar {esperado}"
                )
    
    def test_saltos_de_linea(self):
        """Test con saltos de línea"""
        self.assertTrue(esPalindromoMejorado("a\nn\na"))
    
    def test_tabulaciones(self):
        """Test con tabulaciones"""
        self.assertTrue(esPalindromoMejorado("a\tn\ta"))
    
    def test_caracteres_raros(self):
        """Test con caracteres especiales raros"""
        self.assertTrue(esPalindromoMejorado("@#a$%n&*a"))
    
    def test_cadena_con_todos_caracteres_iguales(self):
        """Test con todos los caracteres iguales"""
        self.assertTrue(esPalindromoMejorado("aaaa"))
        self.assertTrue(esPalindromoMejorado("1111"))
    
    def test_dos_caracteres_palindromo(self):
        """Test con dos caracteres iguales"""
        self.assertTrue(esPalindromoMejorado("aa"))
        self.assertTrue(esPalindromoMejorado("11"))
    
    def test_dos_caracteres_no_palindromo(self):
        """Test con dos caracteres diferentes"""
        self.assertFalse(esPalindromoMejorado("ab"))
        self.assertFalse(esPalindromoMejorado("12"))


if __name__ == '__main__':
    unittest.main(verbosity=2)
