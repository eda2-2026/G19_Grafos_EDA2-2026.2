
import unittest

from app.models.grafo import Grafo
from app.algorithms.bfs import bfs


class TestGrafo(unittest.TestCase):

    def setUp(self):

        self.grafo = Grafo()

        self.usuario = ("usuario", "ana")
        self.livro = ("livro", "hobbit")

    def test_adicionar_vertice(self):

        self.grafo.adicionar_vertice(self.usuario)

        self.assertTrue(
            self.grafo.possui_vertice(self.usuario)
        )

    def test_aresta_bidirecional(self):

        self.grafo.adicionar_aresta(
            self.usuario,
            self.livro
        )

        self.assertIn(
            self.livro,
            self.grafo.obter_vizinhos(self.usuario)
        )

        self.assertIn(
            self.usuario,
            self.grafo.obter_vizinhos(self.livro)
        )

    def test_aresta_duplicada(self):

        for _ in range(2):

            self.grafo.adicionar_aresta(
                self.usuario,
                self.livro
            )

        self.assertEqual(
            self.grafo.quantidade_arestas(),
            1
        )

    def test_restricao_bipartida(self):

        with self.assertRaises(ValueError):

            self.grafo.adicionar_aresta(
                self.usuario,
                ("usuario", "bruno")
            )

    def test_remover_aresta(self):

        self.grafo.adicionar_aresta(
            self.usuario,
            self.livro
        )

        self.grafo.remover_aresta(
            self.usuario,
            self.livro
        )

        self.assertEqual(
            self.grafo.quantidade_arestas(),
            0
        )

    def test_remover_vertice(self):

        self.grafo.adicionar_aresta(
            self.usuario,
            self.livro
        )

        self.grafo.remover_vertice(self.usuario)

        self.assertFalse(
            self.grafo.possui_vertice(self.usuario)
        )

        self.assertEqual(
            self.grafo.grau(self.livro),
            0
        )

    def test_bfs(self):

        bruno = ("usuario", "bruno")
        narnia = ("livro", "narnia")

        self.grafo.adicionar_aresta(
            self.usuario,
            self.livro
        )

        self.grafo.adicionar_aresta(
            self.livro,
            bruno
        )

        self.grafo.adicionar_aresta(
            bruno,
            narnia
        )

        distancias = bfs(
            self.grafo,
            self.usuario
        )

        self.assertEqual(distancias[self.usuario], 0)
        self.assertEqual(distancias[self.livro], 1)
        self.assertEqual(distancias[bruno], 2)
        self.assertEqual(distancias[narnia], 3)

    def test_bfs_limitada(self):

        bruno = ("usuario", "bruno")

        self.grafo.adicionar_aresta(
            self.usuario,
            self.livro
        )

        self.grafo.adicionar_aresta(
            self.livro,
            bruno
        )

        distancias = bfs(
            self.grafo,
            self.usuario,
            profundidade_maxima=1
        )

        self.assertNotIn(bruno, distancias)

    def test_bfs_origem_inexistente(self):

        self.assertEqual(
            bfs(self.grafo, self.usuario),
            {}
        )


if __name__ == "__main__":
    unittest.main()
