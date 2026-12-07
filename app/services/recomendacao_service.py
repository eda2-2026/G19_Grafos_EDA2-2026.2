
from app.models.grafo import Grafo
from app.algorithms.bfs import bfs


class RecomendacaoService:

    def __init__(self, usuarios, livros, emprestimos):

        self.grafo = Grafo()

        self.livros = {
            livro["id"]: livro
            for livro in livros
        }

        self.usuarios = {
            usuario["email"]
            for usuario in usuarios
        }

        self.emprestimos = emprestimos

        self.indisponiveis = {
            emprestimo["book_id"]
            for emprestimo in emprestimos
            if emprestimo.get("return_date") is None
        }

        self.construir_grafo()

    def construir_grafo(self):

        # Adiciona os vértices dos usuários.
        for email in self.usuarios:
            self.grafo.adicionar_vertice(
                ("usuario", email)
            )

        # Adiciona os vértices dos livros.
        for livro_id in self.livros:
            self.grafo.adicionar_vertice(
                ("livro", livro_id)
            )

        # Cria as arestas com base nos empréstimos.
        for emprestimo in self.emprestimos:

            email = emprestimo["user_email"]
            livro_id = emprestimo["book_id"]

            if email not in self.usuarios:
                continue

            if livro_id not in self.livros:
                continue

            self.grafo.adicionar_aresta(
                ("usuario", email),
                ("livro", livro_id)
            )

    def recomendar(self, email, limite=10):

        origem = ("usuario", email)

        if not self.grafo.possui_vertice(origem):
            return []

        distancias = bfs(
            self.grafo,
            origem,
            profundidade_maxima=3
        )

        leitores_semelhantes = {
            vertice
            for vertice, distancia in distancias.items()
            if vertice[0] == "usuario"
            and distancia == 2
        }

        candidatos = [
            vertice
            for vertice, distancia in distancias.items()
            if vertice[0] == "livro"
            and distancia == 3
        ]

        recomendacoes = []

        for candidato in candidatos:

            livro_id = candidato[1]

            leitores_do_livro = (
                self.grafo.obter_vizinhos(candidato)
            )

            pontuacao = len(
                leitores_do_livro
                & leitores_semelhantes
            )

            recomendacoes.append({
                "livro": self.livros[livro_id],
                "pontuacao": pontuacao,
                "disponivel": (
                    livro_id not in self.indisponiveis
                ),
                "motivo": (
                    f"{pontuacao} leitor(es) com "
                    "histórico semelhante ao seu"
                )
            })

        recomendacoes.sort(
            key=lambda item: (
                -item["pontuacao"],
                not item["disponivel"],
                item["livro"]["title"].casefold(),
                item["livro"]["id"]
            )
        )

        if not recomendacoes:
            return self.livros_populares(email, limite)

        return recomendacoes[:limite]

    def livros_populares(self, email, limite=10):

        historico = self.grafo.obter_vizinhos(
            ("usuario", email)
        )

        populares = []

        for livro_id, livro in self.livros.items():

            vertice = ("livro", livro_id)

            if vertice in historico:
                continue

            pontuacao = self.grafo.grau(vertice)

            populares.append({
                "livro": livro,
                "pontuacao": pontuacao,
                "disponivel": (
                    livro_id not in self.indisponiveis
                ),
                "motivo": (
                    f"{pontuacao} leitor(es) no histórico"
                    if pontuacao > 0
                    else "Sugestão do acervo"
                )
            })

        populares.sort(
            key=lambda item: (
                -item["pontuacao"],
                not item["disponivel"],
                item["livro"]["title"].casefold(),
                item["livro"]["id"]
            )
        )

        return populares[:limite]
