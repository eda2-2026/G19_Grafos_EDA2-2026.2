
class Grafo:
    """Grafo bipartido, simples e não direcionado."""

    def __init__(self):
        self.adjacencias = {}

    def adicionar_vertice(self, vertice):
        if vertice[0] not in ("usuario", "livro"):
            raise ValueError("Tipo de vértice inválido.")

        if vertice not in self.adjacencias:
            self.adjacencias[vertice] = set()

    def adicionar_aresta(self, origem, destino):
        if origem[0] == destino[0]:
            raise ValueError(
                "Um grafo bipartido deve conectar "
                "vértices de conjuntos diferentes."
            )

        self.adicionar_vertice(origem)
        self.adicionar_vertice(destino)

        self.adjacencias[origem].add(destino)
        self.adjacencias[destino].add(origem)

    def remover_aresta(self, origem, destino):
        if origem in self.adjacencias:
            self.adjacencias[origem].discard(destino)

        if destino in self.adjacencias:
            self.adjacencias[destino].discard(origem)

    def remover_vertice(self, vertice):
        if vertice not in self.adjacencias:
            return

        for vizinho in self.adjacencias[vertice]:
            self.adjacencias[vizinho].discard(vertice)

        del self.adjacencias[vertice]

    def obter_vizinhos(self, vertice):
        return frozenset(
            self.adjacencias.get(vertice, set())
        )

    def possui_vertice(self, vertice):
        return vertice in self.adjacencias

    def grau(self, vertice):
        return len(self.adjacencias.get(vertice, set()))

    def quantidade_vertices(self):
        return len(self.adjacencias)

    def quantidade_arestas(self):
        return sum(
            len(vizinhos)
            for vizinhos in self.adjacencias.values()
        ) // 2
