## 💻 Sobre o Projeto

Aplicação web em Python para cadastrar usuários e livros, controlar empréstimos e devoluções e trocar mensagens em tempo real. O projeto parte da estrutura BMVC e organiza o código em modelos, controladores, templates e arquivos estáticos, com persistência local em JSON.

## 👥 Alunos Integrantes

*   **[Cauã Nicolas Pereira de Oliveira]** - *231026670*
*   **[João Lucas Ramos dos Reis]** - *211061930*


## 🎥 Vídeo de Apresentação do Projeto

Produzimos um vídeo demonstrativo detalhando o funcionamento prático da aplicação dos grafos sobre o gerenciador de livros...

▶️ **[Clique aqui para assistir diretamente no YouTube](link_aqui)**

> 💡 *Nota: Caso o player acima não carregue ou o link não funcione, você também pode copiar e colar a seguinte URL no seu navegador:*  
> `link_aqui`

## 🧠 Grafos

Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since 1966, when designers at Letraset and James Mosley, the librarian at St Bride Printing Library in London, took a 1914 Cicero translation and scrambled it to make dummy text for Letraset's Body Type sheets. It has survived not only many decades, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised thanks to these sheets and more recently with desktop publishing software like Aldus PageMaker and Microsoft Word including versions of Lorem Ipsum.


## 📊 Complexidade

| Operação | Complexidade |
| :--- | :--- |
| `exemplo1` | (O(log n))|

---

## 📁 Arquivos do Projeto

| Arquivo | Função |
| :--- | :--- |
| `route.py` | Receber requisições, obter campos, definir respostas e iniciar os servidores |
| `Application` | Coordenar autenticação, usuários, livros, empréstimos e renderização |
| `DataRecord` | Carregar/salvar usuários e manter sessões em memória |
| `BookDataRecord` | Carregar/salvar livros e empréstimos, validar cadastros e registrar devoluções |
| `UserAccount` | Representar nome, e-mail e senha de um usuário |
| `SuperAccount` | Especialização de usuário com permissões; não integrada ao fluxo da interface |
| `websocket_server.py` | Gerenciar conexões, mensagens e eventos do chat |
| `app/views/html/` | Definir as páginas da interface |

## 🛠️ Tecnologias Utilizadas

* **Python** (Linguagem utilizada para implementar a estrutura de dados e os algoritmos.)
* **Streamlit** (Desenvolvimento da interface interativa e dos controles do simulador.)
* **SVG (Scalable Vector Graphics)** (Representação gráfica da árvore, dos nós e das conexões entre eles.)

## 🔧 Como Executar o Projeto
## Simulador de Árvore Rubro-Negra — Front-end

Interface inicial em Streamlit com visualização SVG demonstrativa.

## Executar
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install streamlit
streamlit run app.py
```

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## Funcionalidades

| Área | Implementação existente |
| --- | --- |
| Usuários | Cadastro com nome, e-mail, senha e confirmação; listagem de usuários |
| Autenticação | Login por e-mail e senha, cookie de sessão e logout |
| Perfil | Consulta, atualização dos dados e exclusão da própria conta |
| Livros | Cadastro de título, autor, editora, ano e ISBN; listagem do acervo |
| Empréstimos | Registro por e-mail e ID do livro; consulta de empréstimos ativos |
| Devoluções | Registro de devolução e consulta do histórico |
| Chat | Mensagens em tempo real, histórico persistido e lista de conectados |

Não há implementação de reservas, multas, prazo de devolução, edição/exclusão de livros ou gestão de múltiplos exemplares de um mesmo registro.

## Tecnologias

| Tecnologia | Utilização |
| --- | --- |
| Python 3 | Backend e regras de negócio |
| Bottle | Rotas HTTP, cookies e templates `.tpl` |
| python-socketio | Eventos e comunicação do chat |
| Eventlet | Servidor WSGI do Socket.IO |
| HTML, CSS e JavaScript | Interface e requisições ao backend |
| JSON | Persistência local |
| Docker | Configuração inicial de contêiner, com pendências |

Os testes locais foram executados com Python 3.9. As dependências diretas e o Engine.IO estão fixados em `requirements.txt`. O Dockerfile declara Python 3.12; a imagem Docker ainda não foi validada em execução.

As dependências externas importadas pelo backend são `bottle`, `eventlet` e `python-socketio`. A tela de gerenciamento carrega o cliente Socket.IO 4.5.4 via CDN, exigindo internet para esse recurso.

O projeto demonstra composição em `Application`, que utiliza instâncias de `DataRecord` e `BookDataRecord`, encapsulamento por atributos com prefixo `__` e herança em `SuperAccount`. A separação MVC é parcial: classes de persistência também implementam regras de negócio e algumas rotas renderizam templates diretamente.



## Execução local

Os comandos abaixo são para Linux/Bash. É necessário ter Python 3, `pip` e `venv`. Os comandos abaixo partem da raiz do projeto. O ponto de entrada ajusta o diretório de trabalho para localizar templates e dados mesmo quando chamado por caminho absoluto.

### 1. Preparar o ambiente

```bash
cd /caminho/para/Projeto_OO
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 2. Preparar os dados

Os JSON locais não são versionados. Em uma cópia nova, execute este comando para criar listas vazias. Arquivos existentes serão preservados.

```bash
python - <<'PY'
from pathlib import Path

folder = Path("app/controllers/db")
folder.mkdir(parents=True, exist_ok=True)
for name in ("user_accounts.json", "books.json", "loans.json", "websocket.json"):
    path = folder / name
    if not path.exists():
        path.write_text("[]\n", encoding="utf-8")
PY
```

Use `[]`, não arquivos vazios. JSON inválido em `books.json` não é tratado pelo carregamento atual. Uma instalação nova começa sem usuários; utilize `/register` para criar sua conta.

### 3. Iniciar

```bash
python route.py
```

| Serviço | Endereço configurado |
| --- | --- |
| Interface web | `http://127.0.0.1:8080` |
| Socket.IO | `http://localhost:5000` |

A raiz `/` redireciona para `/portal`. O chat inicia automaticamente; não execute seu servidor separadamente. Encerre com `Ctrl+C` e use `deactivate` para sair do ambiente virtual.

O servidor HTTP utiliza `debug=True`. As portas são 8080 e 5000. `APP_HOST` permite configurar o endereço de escuta; por padrão é `localhost`, e no Docker é `0.0.0.0`. O cookie funciona em HTTP local e recebe a opção `Secure` em requisições HTTPS. Não há carregamento automático de `.env`.

## Como utilizar

Com a aplicação iniciada:

1. Acesse `/register` e cadastre um usuário com dados fictícios.
2. Entre em `/portal` com e-mail e senha.
3. No gerenciamento, cadastre livros e consulte sua disponibilidade no acervo.
4. Registre um empréstimo selecionando o leitor e um livro disponível.
5. Consulte os empréstimos ativos e registre uma devolução.
6. Confira o histórico de devoluções.
7. Utilize o chat; abra outra sessão de navegador para verificar a comunicação.
8. Acesse o perfil para atualizar os dados ou excluir a conta.

## Rotas HTTP

| Método | Rota | Finalidade / entrada |
| --- | --- | --- |
| GET | `/` | Redirecionar ao portal |
| GET | `/static/<filepath:path>` | Servir arquivos de `app/static` |
| GET | `/helper` | Exibir ajuda do BMVC |
| GET | `/register` | Exibir cadastro de usuário |
| POST | `/register` | Formulário: `username`, `email`, `password`, `confirm_password` |
| GET | `/portal` | Exibir login |
| POST | `/portal` | Formulário: `email`, `password`; criar cookie de sessão |
| POST | `/logout` | Remover sessão e redirecionar ao portal |
| GET | `/gerenciamento` | Exibir painel; exige sessão válida |
| GET | `/cadastrar_livro` | Exibir cadastro de livro |
| POST | `/cadastrar_livro` | Formulário: `title`, `author`, `publisher`, `year`, `isbn` |
| GET | `/ver_livros` | Listar livros |
| GET | `/ver_usuarios` | Listar nomes e e-mails |
| GET | `/emprestar_livro` | Exibir formulário de empréstimo |
| POST | `/emprestar_livro` | JSON: `email`, `book_id`; ou formulário: `user_email`, `book_id` |
| GET | `/ver_emprestimos` | Listar empréstimos ativos |
| GET | `/devolucao` | Exibir tela de devolução |
| POST | `/devolver_livro` | JSON: `loan_id`, `return_date` |
| GET | `/historico_devolucoes` | Listar empréstimos devolvidos |
| GET | `/perfil` | Exibir perfil da sessão atual |
| POST | `/perfil` | Formulário: `username`, `email`, `password`, `confirm_password` |
| POST | `/perfil/excluir` | Excluir conta da sessão atual |
| GET | `/get_username` | Consultar nome do usuário da sessão |
| GET | `/get_messages` | Retornar histórico do chat em JSON |

As respostas misturam HTML, redirecionamentos e strings JSON. Operações JSON normalmente retornam `success` e `message` ou `redirect`, mas o cabeçalho `Content-Type` não é padronizado. Falhas de validação geralmente usam status 400; login inválido usa 401. Nem todas as rotas exigem autenticação.

## Chat em tempo real

O chat usa Socket.IO; um cliente WebSocket genérico não substitui diretamente seu cliente de protocolo.

| Evento | Direção | Dados / comportamento |
| --- | --- | --- |
| `connect` | Cliente → servidor | Adiciona conexão inicialmente como “Anônimo” |
| `set_username` | Cliente → servidor | Recebe uma string com o nome exibido |
| `send_message` | Cliente → servidor | Recebe `{"user": "Nome", "message": "Olá!"}` |
| `receive_message` | Servidor → clientes | Envia `id`, `user`, `message` e `timestamp` |
| `update_users` | Servidor → clientes | Envia lista de nomes conectados |
| `disconnect` | Cliente → servidor | Remove conexão e atualiza a lista |

Mensagens ficam em `websocket.json`; conexões ficam em memória. O histórico é carregado por `GET /get_messages`. O servidor não valida a identidade enviada pelo cliente contra a sessão HTTP e aceita qualquer origem com `cors_allowed_origins="*"`.

## Persistência e regras de negócio

Os arquivos em `app/controllers/db/` contêm listas JSON.

| Arquivo | Campos por registro |
| --- | --- |
| `user_accounts.json` | `username`, `email`, `password` |
| `books.json` | `id`, `title`, `author`, `publisher`, `year`, `isbn` |
| `loans.json` | `loan_id`, `user_email`, `book_id`, `loan_date`, `return_date` |
| `websocket.json` | `id`, `user`, `message`, `timestamp` |

- Cadastro de usuários verifica duplicidade por comparação exata de e-mail, sem normalização.
- Livros, empréstimos, mensagens e sessões recebem identificadores UUID.
- Título e autor aceitam apenas letras e espaços; números e pontuação são rejeitados.
- O ano deve ser inteiro positivo e não pode ultrapassar o ano atual.
- ISBN não tem validação de formato ou unicidade.
- Empréstimos exigem livro existente e sem outro empréstimo ativo. O backend não confirma se o e-mail pertence a um usuário cadastrado.
- `return_date: null` indica empréstimo ativo. Preencher esse campo registra a devolução e libera o livro.
- A data de devolução recebida não tem validação cronológica no backend.
- Datas geradas pelo servidor usam horário local do processo e formato `YYYY-MM-DD HH:MM:SS`, sem fuso explícito.
- Sessões ficam em memória e desaparecem ao reiniciar. O cookie dura uma hora; não há expiração equivalente no armazenamento das sessões.

Os JSON são regravados integralmente, sem transações ou bloqueio de concorrência. Para backup, pare a aplicação e copie a pasta de dados para um local privado. Não publique usuários reais, senhas ou conversas no repositório.

## Docker

O Dockerfile instala `requirements.txt`, copia o código e executa `route.py`. Os servidores escutam em `0.0.0.0` dentro do contêiner. Os JSON locais ficam fora da imagem e são disponibilizados por volume:

```bash
docker build -t projeto-oo .
docker run --rm --name projeto-oo \
  -p 127.0.0.1:8080:8080 \
  -p 127.0.0.1:5000:5000 \
  -v "$PWD/app/controllers/db:/bmeta/app/controllers/db" \
  projeto-oo
```

Também é possível executar `bash bmvc_setup.sh`. As portas publicadas ficam restritas à máquina local. A configuração foi corrigida, mas o build e a execução Docker ainda não foram testados; a execução Python local foi verificada.

`docker_install.sh` é um script antigo para Ubuntu 20.04 e não é necessário para executar o projeto com Python.




Não há arquivo de licença no projeto. Os responsáveis devem definir uma licença antes de declarar permissões de uso e redistribuição.

O README original identifica a base como **BMVC**. Autoria individual, instituição e licença dessa base não estão especificadas nos arquivos consultados; os responsáveis devem completar esses créditos com informações verificadas.
