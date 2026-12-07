
import unittest

from app.services.recomendacao_service import (
    RecomendacaoService
)


class TestRecomendacao(unittest.TestCase):

    def setUp(self):

        self.usuarios = [
            {"email": "ana"},
            {"email": "bruno"},
            {"email": "carlos"},
            {"email": "novo"}
        ]

        self.livros = [
            {"id": "1", "title": "O Hobbit"},
            {"id": "2", "title": "Narnia"},
            {"id": "3", "title": "Harry Potter"},
            {"id": "4", "title": "Percy Jackson"}
        ]

        relacoes = [
            ("ana", "1"),
            ("ana", "2"),
            ("bruno", "2"),
            ("bruno", "3"),
            ("carlos", "2"),
            ("carlos", "3"),
            ("carlos", "4")
        ]

        self.emprestimos = [
            {
                "user_email": email,
                "book_id": livro,
                "return_date": "2026-12-01"
            }
            for email, livro in relacoes
        ]

        self.service = RecomendacaoService(
            self.usuarios,
            self.livros,
            self.emprestimos
        )

    def test_recomendacao_personalizada(self):

        resultado = self.service.recomendar("ana")

        self.assertEqual(
            resultado[0]["livro"]["id"],
            "3"
        )

        self.assertEqual(
            resultado[1]["livro"]["id"],
            "4"
        )

    def test_pontuacao(self):

        resultado = self.service.recomendar("ana")

        self.assertEqual(
            resultado[0]["pontuacao"],
            2
        )

        self.assertEqual(
            resultado[1]["pontuacao"],
            1
        )

    def test_excluir_historico(self):

        resultado = self.service.recomendar("ana")

        ids = {
            item["livro"]["id"]
            for item in resultado
        }

        self.assertNotIn("1", ids)
        self.assertNotIn("2", ids)

    def test_usuario_sem_historico(self):

        resultado = self.service.recomendar("novo")

        self.assertEqual(
            resultado[0]["livro"]["id"],
            "2"
        )

    def test_usuario_inexistente(self):

        self.assertEqual(
            self.service.recomendar("inexistente"),
            []
        )

    def test_limite_recomendacoes(self):

        resultado = self.service.recomendar(
            "ana",
            limite=1
        )

        self.assertEqual(len(resultado), 1)

    def test_emprestimo_duplicado(self):

        emprestimos = self.emprestimos + [
            self.emprestimos[0]
        ]

        service = RecomendacaoService(
            self.usuarios,
            self.livros,
            emprestimos
        )

        self.assertEqual(
            service.grafo.quantidade_arestas(),
            7
        )

    def test_livro_indisponivel(self):

        emprestimos = self.emprestimos + [{
            "user_email": "bruno",
            "book_id": "3",
            "return_date": None
        }]

        service = RecomendacaoService(
            self.usuarios,
            self.livros,
            emprestimos
        )

        resultado = service.recomendar("ana")

        self.assertFalse(
            resultado[0]["disponivel"]
        )

    def test_exportacao_grafo(self):

        dados = self.service.exportar_grafo("ana")

        self.assertEqual(len(dados["vertices"]), 7)
        self.assertEqual(len(dados["arestas"]), 7)

        self.assertTrue(
            all(
                vertice["nivel"] <= 3
                for vertice in dados["vertices"]
            )
        )


if __name__ == "__main__":
    unittest.main()
