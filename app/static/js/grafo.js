
document.addEventListener("DOMContentLoaded", async () => {

    const container = document.getElementById("grafo");

    if (!container) return;

    const namespace = "http://www.w3.org/2000/svg";

    function criarElemento(tag, atributos) {

        const elemento = document.createElementNS(
            namespace,
            tag
        );

        for (const [chave, valor] of Object.entries(atributos)) {
            elemento.setAttribute(chave, valor);
        }

        return elemento;
    }

    try {

        const resposta = await fetch("/api/grafo");

        if (!resposta.ok) {
            throw new Error("Não foi possível carregar o grafo.");
        }

        const dados = await resposta.json();

        const vertices = dados.vertices;
        const arestas = dados.arestas;

        if (!vertices.length) {
            container.textContent = "Nenhum vértice encontrado.";
            return;
        }

        const grupos = [[], [], [], []];

        vertices.forEach(vertice => {
            grupos[vertice.nivel].push(vertice);
        });

        grupos.forEach(grupo => {
            grupo.sort((a, b) =>
                a.label.localeCompare(b.label)
            );
        });

        const largura = 1000;

        const altura = Math.max(
            300,
            ...grupos.map(grupo => grupo.length * 85 + 90)
        );

        const svg = criarElemento("svg", {
            viewBox: `0 0 ${largura} ${altura}`,
            role: "img",
            "aria-label": "Grafo de recomendações por níveis da BFS"
        });

        const posicoes = {};

        grupos.forEach((grupo, nivel) => {

            grupo.forEach((vertice, indice) => {

                posicoes[vertice.id] = {
                    x: 125 + nivel * 250,
                    y: 45 + (
                        (indice + 0.5) *
                        (altura - 70) / grupo.length
                    )
                };

            });

        });

        const titulos = [
            "Você",
            "Seu histórico",
            "Leitores semelhantes",
            "Recomendações"
        ];

        titulos.forEach((titulo, nivel) => {

            const texto = criarElemento("text", {
                x: 125 + nivel * 250,
                y: 24,
                "text-anchor": "middle",
                "font-size": 14,
                "font-weight": 600,
                fill: "#173f35"
            });

            texto.textContent = titulo;

            svg.appendChild(texto);
        });

        // Desenha as arestas.
        arestas.forEach(aresta => {

            const origem = posicoes[aresta.origem];
            const destino = posicoes[aresta.destino];

            if (!origem || !destino) return;

            const linha = criarElemento("line", {
                x1: origem.x,
                y1: origem.y,
                x2: destino.x,
                y2: destino.y,
                stroke: "#a4b5aa",
                "stroke-width": 1.8
            });

            svg.appendChild(linha);

        });

        // Desenha os vértices.
        vertices.forEach(vertice => {

            const posicao = posicoes[vertice.id];

            let cor = "#64748b";

            if (vertice.nivel === 0) {
                cor = "#2563eb";
            } else if (vertice.nivel === 3) {
                cor = "#2d6649";
            } else if (vertice.tipo === "livro") {
                cor = "#0d9488";
            }

            const grupo = criarElemento("g", {});

            const retangulo = criarElemento("rect", {
                x: posicao.x - 95,
                y: posicao.y - 24,
                width: 190,
                height: 48,
                rx: 9,
                fill: cor
            });

            const texto = criarElemento("text", {
                x: posicao.x,
                y: posicao.y + 4,
                fill: "white",
                "text-anchor": "middle",
                "font-size": 12
            });

            texto.textContent =
                vertice.label.length > 25
                    ? vertice.label.slice(0, 22) + "..."
                    : vertice.label;

            const tooltip = criarElemento("title", {});

            tooltip.textContent = vertice.label;

            grupo.appendChild(tooltip);
            grupo.appendChild(retangulo);
            grupo.appendChild(texto);

            svg.appendChild(grupo);

        });

        container.replaceChildren(svg);

    } catch (erro) {

        container.textContent =
            "Não foi possível visualizar o grafo.";

        console.error(erro);

    }

});
