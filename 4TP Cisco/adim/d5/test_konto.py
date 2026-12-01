import unittest
from d5.konto import Konto

class KontoTest(unittest.TestCase):
    def setUp(self):

        self.konto = Konto("Jan", 100)
    def test_wplataPoprawna(self):
        suma_konta = self.konto.wplac(100)
        self.assertEqual(suma_konta, 200)
    def test_wplataZlyTypDanych(self):
        with self.assertRaises(TypeError):
            sume_konta = self.konto.wplac("nerka")
    def test_wplataKwotaUjemna(self):
        with self.assertRaises(ValueError):
            sume_konta = self.konto.wplac(-100)

    def tedt_wyplataPoprawna(self):
        suma_konta = self.konto.wyplac(100)
        self.assertEqual(suma_konta, 100)

    def test_wyplataZaDuza(self):
        with self.assertRaises(ValueError):
            suma_konta = self.konto.wplac(300)
