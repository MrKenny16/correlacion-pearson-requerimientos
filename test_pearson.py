import unittest
from pearson import calcular_pearson, interpretar_correlacion


class TestPearson(unittest.TestCase):
    def test_correlacion_positiva_perfecta(self):
        res = calcular_pearson([1, 2, 3, 4, 5], [2, 4, 6, 8, 10])
        self.assertAlmostEqual(res["r"], 1.0, places=6)
        self.assertAlmostEqual(res["r2"], 1.0, places=6)
        self.assertEqual(res["n"], 5)
        self.assertEqual(res["interpretacion"], "Correlacion positiva muy fuerte")

    def test_correlacion_negativa_perfecta(self):
        res = calcular_pearson([1, 2, 3, 4], [8, 6, 4, 2])
        self.assertAlmostEqual(res["r"], -1.0, places=6)
        self.assertEqual(res["interpretacion"], "Correlacion negativa muy fuerte")

    def test_correlacion_real(self):
        horas = [1, 2, 3, 4, 5, 6]
        calificaciones = [55, 62, 68, 75, 82, 91]
        res = calcular_pearson(horas, calificaciones)
        self.assertAlmostEqual(res["r"], 0.9981, places=4)
        self.assertAlmostEqual(res["media_x"], 3.5, places=4)

    def test_longitud_diferente(self):
        with self.assertRaises(ValueError):
            calcular_pearson([1, 2, 3], [1, 2])

    def test_pocos_datos(self):
        with self.assertRaises(ValueError):
            calcular_pearson([5], [10])

    def test_varianza_cero(self):
        with self.assertRaises(ValueError):
            calcular_pearson([3, 3, 3], [1, 2, 3])

    def test_correlacion_nula(self):
        self.assertEqual(interpretar_correlacion(0.0), "Correlacion nula")


if __name__ == "__main__":
    unittest.main()
