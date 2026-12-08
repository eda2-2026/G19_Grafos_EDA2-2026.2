% rebase('app/views/html/layout', title='Recomendações', subtitle='Descubra novas leituras por meio da sua rede de interesses.', active='recomendacoes')

<section class="welcome-banner">
    <div>
        <span class="eyebrow">RECOMENDAÇÃO INTELIGENTE</span>
        <h2>Olá, {{user.username}}!</h2>
        <p>
            Encontre livros relacionados ao seu histórico de empréstimos
            utilizando algoritmos de grafos.
        </p>
    </div>
</section>

<section class="stats-grid">
    <article class="stat-card">
        <span class="stat-label">Usuários</span>
        <strong>{{estatisticas['usuarios']}}</strong>
        <small>Leitores cadastrados</small>
    </article>
    <article class="stat-card">
        <span class="stat-label">Livros</span>
        <strong>{{estatisticas['livros']}}</strong>
        <small>Livros no acervo</small>
    </article>
    <article class="stat-card">
        <span class="stat-label">Vértices</span>
        <strong>{{estatisticas['vertices']}}</strong>
        <small>Nós do grafo</small>
    </article>
    <article class="stat-card">
        <span class="stat-label">Arestas</span>
        <strong>{{estatisticas['arestas']}}</strong>
        <small>Conexões distintas</small>
    </article>
</section>

<section class="panel">
    <div class="panel-heading">
        <div>
            <h2>Recomendações para você</h2>
            <p>Livros selecionados pela rede de empréstimos.</p>
        </div>
    </div>

    % if recomendacoes:
    <div class="recommendation-grid">
        % for item in recomendacoes:
        % livro = item['livro']
        <article class="recommendation-card">
            <div class="recommendation-cover">
                <svg aria-hidden="true"><use href="/static/img/icons.svg#book"></use></svg>
            </div>
            <h3>{{livro['title']}}</h3>
            <p class="help">{{livro.get('author', '')}}</p>
            <div class="recommendation-score">{{item['pontuacao']}} ponto(s)</div>
            <p class="help">{{item['motivo']}}</p>
            % if item['disponivel']:
            <span class="badge success">Disponível</span>
            % else:
            <span class="badge warning">Emprestado</span>
            % end
            <a class="button secondary" href="/ver_livros">Consultar acervo</a>
        </article>
        % end
    </div>
    % else:
    <div class="empty-state">
        <h3>Nenhuma recomendação disponível</h3>
        <p>Cadastre novos livros ou amplie seu histórico de empréstimos.</p>
        <a class="button" href="/ver_livros">Explorar acervo</a>
    </div>
    % end
</section>

<section class="panel">
    <div class="panel-heading">
        <div>
            <h2>Sua rede de leitura</h2>
            <p>Níveis da busca em largura (BFS) a partir de você, até a profundidade 3.</p>
        </div>
    </div>
    <div id="grafo" class="graph-container" aria-live="polite">Carregando grafo...</div>
</section>

<section class="panel">
    <div class="panel-heading">
        <h2>Como funciona?</h2>
    </div>
    <div class="panel-body">
        <p>O sistema utiliza um grafo bipartido para conectar usuários e livros.</p>
        <p>
            A busca em largura (BFS) identifica leitores com interesses semelhantes
            e encontra novas possibilidades de leitura.
        </p>
        <p>
            Quando não existem conexões suficientes, são apresentadas sugestões do
            acervo ordenadas pela popularidade.
        </p>
    </div>
</section>

<script src="/static/js/grafo.js" defer></script>
