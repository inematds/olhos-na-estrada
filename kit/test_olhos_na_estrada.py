import io
import unittest
from contextlib import redirect_stdout, redirect_stderr

import olhos_na_estrada as o


class Conta(unittest.TestCase):
    def test_80_kmh_passa_de_20_metros_por_segundo(self):
        self.assertAlmostEqual(o.metros_por_segundo(80), 22.222, places=3)
        self.assertGreater(o.metros_por_segundo(80), 20)

    def test_distancia_cega(self):
        self.assertAlmostEqual(o.distancia_cega(80, 2), 44.444, places=3)
        self.assertEqual(o.distancia_cega(0, 5), 0)

    def test_ganho_32(self):
        self.assertAlmostEqual(o.reacao_com_ganho(1.0, 32), 0.68)
        c = o.comparar(80, 1.0, 32)
        self.assertAlmostEqual(c["antes_m"], 22.222, places=3)
        self.assertAlmostEqual(c["depois_m"], 15.111, places=3)
        self.assertAlmostEqual(c["economia_m"], 7.111, places=3)

    def test_sem_ganho_nada_muda(self):
        c = o.comparar(60, 1.5, 0)
        self.assertEqual(c["economia_m"], 0)

    def test_valores_invalidos(self):
        for f, args in [(o.metros_por_segundo, (-1,)), (o.distancia_cega, (80, -1)),
                        (o.reacao_com_ganho, (1, 100)), (o.reacao_com_ganho, (1, -5))]:
            with self.assertRaises(ValueError):
                f(*args)


class Linha(unittest.TestCase):
    def roda(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            try:
                code = o.main(list(args))
            except SystemExit as e:
                code = e.code
        return code, out.getvalue(), err.getvalue()

    def test_olhar(self):
        code, out, _ = self.roda("--kmh", "80", "--olhar", "2")
        self.assertEqual(code, 0)
        self.assertIn("44.4 m", out)

    def test_comparar(self):
        code, out, _ = self.roda("--kmh", "80", "--reacao", "1", "--ganho", "32")
        self.assertEqual(code, 0)
        self.assertIn("7.1 m a menos", out)

    def test_tabela(self):
        code, out, _ = self.roda("--tabela")
        self.assertEqual(code, 0)
        self.assertIn("120", out)

    def test_erro_sem_dados(self):
        code, _, _ = self.roda("--kmh", "80")
        self.assertEqual(code, 2)

    def test_ganho_invalido(self):
        code, _, err = self.roda("--kmh", "80", "--reacao", "1", "--ganho", "150")
        self.assertEqual(code, 2)
        self.assertIn("ganho", err)


if __name__ == "__main__":
    unittest.main()
