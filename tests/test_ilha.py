import csv
import tempfile
import unittest

from ilha import dados, formulas


class TestDados(unittest.TestCase):
    def test_csv_bem_formados(self):
        for t in dados.tabelas():
            with open(dados.PASTA / f"{t}.csv", encoding="utf-8") as f:
                linhas = list(csv.reader(f))
            for linha in linhas:
                self.assertEqual(len(linha), len(linhas[0]), f"{t}: {linha}")

    def test_aniversarios_unicos(self):
        datas = [(m["estacao"], m["dia"]) for m in dados.carregar("moradores")]
        self.assertEqual(len(datas), len(set(datas)))

    def test_doze_casaveis(self):
        n = sum(m["casavel"] == "sim" for m in dados.carregar("moradores"))
        self.assertEqual(n, 12)

    def test_81_pratos(self):
        self.assertEqual(len(dados.carregar("receitas_culinaria")), 81)

    def test_exportar(self):
        with tempfile.TemporaryDirectory() as tmp:
            destino = dados.exportar(tmp)
            self.assertTrue((destino / "stardew.db").exists())


class TestFormulas(unittest.TestCase):
    def cultura(self, nome):
        return next(c for c in dados.carregar("culturas") if c["nome"] == nome)

    def test_ouro_por_dia_confere_com_a_wiki(self):
        esperado = {"Parsnip": 3.75, "Blueberry": 20.8, "Cranberries": 18.89,
                    "Hops": 13.52, "Starfruit": 26.92}
        for nome, valor in esperado.items():
            r = formulas.lucro_cultura(self.cultura(nome))
            self.assertAlmostEqual(r["ouro_por_dia"], valor, 2, nome)

    def test_presente_maximo(self):
        self.assertEqual(
            formulas.pontos_presente("amado", "iridio", aniversario=True), 960)

    def test_preco_e_nivel(self):
        self.assertEqual(formulas.preco(175, "ouro"), 262)
        self.assertEqual(formulas.nivel(15000), 10)
        self.assertEqual(formulas.nivel(99), 0)


if __name__ == "__main__":
    unittest.main()
