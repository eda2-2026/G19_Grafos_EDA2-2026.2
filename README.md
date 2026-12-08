## 💻 Sobre o Projeto

Aplicação web em Python para cadastrar usuários e livros, controlar empréstimos e devoluções e trocar mensagens em tempo real. O projeto parte da estrutura BMVC e organiza o código em modelos, controladores, templates e arquivos estáticos, com persistência local em JSON.

## 👥 Alunos Integrantes

*   **[Cauã Nicolas Pereira de Oliveira]** - *231026670*
*   **[João Lucas Ramos dos Reis]** - *211061930*


## 🎥 Vídeo de Apresentação do Projeto

Produzimos um vídeo demonstrativo detalhando o funcionamento prático da aplicação dos grafos sobre o gerenciador de livros...

▶️ **[Clique aqui para assistir diretamente no YouTube](https://www.youtube.com/watch?v=yejKUE6t_14)**

> 💡 *Nota: Caso o player acima não carregue ou o link não funcione, você também pode copiar e colar a seguinte URL no seu navegador:*  
> `https://www.youtube.com/watch?v=yejKUE6t_14`

## 🧠 Funcionamento do Grafo no Gerenciador de Livros
Com base no cenário (**imagem 1**), temos um grafo bipartido composto por quatro usuários, quatro livros e sete arestas. Podemos representá-lo visualmente e demonstrar como a BFS gera as recomendações para Ana.

<img width="620" height="811" alt="representacao_completa" src="https://github.com/user-attachments/assets/2f3f48ce-d40c-46ea-b077-dc71809fda2e" />

**Imagem 1** 

### Execução visual da BFS para Ana
Agora, vamos utilizar Ana como vértice de origem e executar a busca em largura até a profundidade 3.

<img width="612" height="687" alt="caminho_bfs" src="https://github.com/user-attachments/assets/50de5ad7-2a7a-474f-8718-7824fe5ec133" />

**Imagem 2**

### Resultado das recomendações para Daniel
Como Daniel é um vértice isolado, a BFS não consegue encontrar outros vértices a partir dele. Nesse caso, o sistema utiliza o grau dos vértices dos livros como critério de popularidade.

<img width="625" height="360" alt="grau_recomendacao" src="https://github.com/user-attachments/assets/b6aae995-fc9f-4252-be3b-ac2b3d360860" />

**Imagem 3**



## 📊 Complexidade

| Operação | Complexidade |
| :--- | :--- |
| `Adicionar vértice` | O(1)|
| `Adicionar aresta` | O(1)|
| `Remover aresta` | O(1)|
| `Remover vértice` | O(grau(v)|
| `Obter vizinhos (cópia)` | O(grau(v)|
| `Consultar grau` | O(1)|
| `Contar arestas` | O(v)|
| `Armazenamento` | O(v + e)|

---

## 📁 Arquivos do Projeto

| Arquivo | Função |
| :--- | :--- |
| `route.py` | Implementação das rotas de recomendações e da API de visualização do grafo. |
| `application.py` | Integração do serviço de recomendação com os dados existentes na aplicação. |
| `DataRecord` | Carregar/salvar usuários e manter sessões em memória |
| `books_data_record.py` | Disponibilização do histórico completo de empréstimos para a construção das arestas. |
| `UserAccount` | Representar nome, e-mail e senha de um usuário |
| `SuperAccount` | Especialização de usuário com permissões; não integrada ao fluxo da interface |
| `websocket_server.py` | Gerenciar conexões, mensagens e eventos do chat |
| `app/views/html/` | Definir as páginas da interface |
| `grafo.py` | Implementação do grafo bipartido, utilizando lista de adjacência para gerenciar vértices e arestas. |
| `bfs.py` | Implementação do algoritmo de busca em largura (BFS), responsável por percorrer os níveis do grafo. |
| `recomendacao_service.py` | Construção do grafo, geração de recomendações personalizadas, cálculo de pontuações e popularidade dos livros. |
| `recomendacoes.tpl` | Interface responsável por apresentar os livros recomendados e as estatísticas do grafo. |
| `grafo.js` | Renderização visual dos vértices, arestas e níveis da BFS utilizando JavaScript e SVG. |
| `test_grafo.py` | Testes unitários da estrutura de grafos e do algoritmo BFS. |
| `test_recomendacao.py` | Testes unitários das regras de recomendação, pontuação e popularidade. |

## 🛠️ Tecnologias Utilizadas
| Tecnologia | Utilização |
| --- | --- |
| Python 3 | Backend e regras de negócio |
| Bottle | Rotas HTTP, cookies e templates `.tpl` |
| python-socketio | Eventos e comunicação do chat |
| Eventlet | Servidor WSGI do Socket.IO |
| HTML, CSS e JavaScript | Interface e requisições ao backend |
| JSON | Persistência local |
| Docker | Configuração inicial de contêiner, com pendências |

## 🔧 Como Executar o Projeto

```bash
python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip

python -m pip install -r requirements.txt

python route.py
```

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.







Não há arquivo de licença no projeto. Os responsáveis devem definir uma licença antes de declarar permissões de uso e redistribuição.

O README original identifica a base como **BMVC**. Autoria individual, instituição e licença dessa base não estão especificadas nos arquivos consultados; os responsáveis devem completar esses créditos com informações verificadas.
