
from collections import deque


def bfs(grafo, origem, profundidade_maxima=None):
    """Executa uma busca em largura a partir da origem."""

    if not grafo.possui_vertice(origem):
        return {}

    fila = deque([origem])

    distancias = {
        origem: 0
    }

    while fila:
        vertice_atual = fila.popleft()

        profundidade = distancias[vertice_atual]

        if (
            profundidade_maxima is not None
            and profundidade >= profundidade_maxima
        ):
            continue

        for vizinho in grafo.obter_vizinhos(vertice_atual):

            if vizinho not in distancias:

                distancias[vizinho] = profundidade + 1

                fila.append(vizinho)

    return distancias
