# Sistema de Chamados Técnicos com Docker Compose

## Capa

**Instituição:** FIB  
**Curso:** Ciência da Computação  
**Disciplina:** Tópicos em Computação  
**Professor:** Claudines Torres  
**Aluno:** Kaynan Nascimento Milena Ramos Leonardo Neto  
**Projeto:** Sistema de Chamados Técnicos com Docker Compose  
**Ano:** 2026  

---

# 1. Introdução

A utilização de containers se tornou uma prática comum no desenvolvimento de aplicações modernas, principalmente por facilitar a padronização de ambientes, a implantação de sistemas e a organização de serviços independentes.

Com ferramentas como Docker e Docker Compose, é possível executar diferentes partes de uma aplicação, como frontend, backend e banco de dados, de forma isolada, porém integrada.

Neste projeto, foi desenvolvido um **Sistema de Chamados Técnicos** com o objetivo de aplicar, de forma prática, os conceitos de containerização e orquestração de serviços.

A aplicação permite cadastrar, listar, filtrar, atualizar e excluir chamados técnicos, simulando um ambiente simples de suporte interno.

O projeto foi estruturado com três serviços principais:

- frontend;
- backend;
- banco de dados.

O frontend foi desenvolvido com HTML, CSS e JavaScript, sendo servido por Nginx. O backend foi desenvolvido com FastAPI em Python, responsável pela API REST. O banco de dados utilizado foi o PostgreSQL, com persistência de dados por meio de volume Docker.

---

# 2. Objetivo

O objetivo principal deste trabalho é desenvolver uma aplicação funcional utilizando Docker Compose para orquestrar múltiplos containers.

Os objetivos específicos são:

- demonstrar o uso de Dockerfile;
- criar uma aplicação com frontend, backend e banco de dados;
- utilizar Docker Compose para subir todos os serviços;
- configurar uma rede Docker para comunicação entre containers;
- utilizar volume para persistência dos dados;
- criar uma API REST funcional;
- integrar o frontend com o backend;
- armazenar os dados em PostgreSQL;
- documentar a aplicação e seu funcionamento.

---

# 3. Descrição do Sistema

O sistema desenvolvido simula uma plataforma de suporte técnico. Nele, o usuário pode abrir chamados relacionados a problemas de hardware, software, rede, acesso ou outros tipos de solicitação.

Cada chamado possui os seguintes dados:

- título;
- descrição;
- nome do solicitante;
- categoria;
- responsável técnico;
- prioridade;
- status;
- data de criação;
- data da última atualização.

O sistema também possui uma área de estatísticas, exibindo a quantidade total de chamados, chamados abertos, chamados em andamento, chamados resolvidos, chamados por categoria e chamados não atribuídos.

Mesmo quando um chamado é marcado como resolvido, ele continua aparecendo na listagem. Isso acontece porque o sistema mantém o histórico dos chamados. Caso o usuário queira visualizar apenas chamados abertos, em andamento ou resolvidos, pode utilizar os filtros disponíveis na interface.

---

# 4. Tecnologias Utilizadas

| Tecnologia | Utilização no projeto |
|---|---|
| Docker | Containerização dos serviços |
| Docker Compose | Orquestração dos containers |
| Python | Linguagem utilizada no backend |
| FastAPI | Framework utilizado para construção da API |
| SQLAlchemy | Comunicação entre backend e banco de dados |
| PostgreSQL | Banco de dados relacional |
| HTML | Estrutura da interface |
| CSS | Estilização da aplicação |
| JavaScript | Integração do frontend com a API |
| Nginx | Servidor utilizado para servir o frontend |
| Swagger | Documentação automática da API |

---

# 5. Arquitetura do Projeto

A aplicação foi dividida em três serviços principais:

| Serviço | Tecnologia | Função |
|---|---|---|
| frontend | Nginx + HTML/CSS/JS | Interface visual do sistema |
| backend | FastAPI | API REST da aplicação |
| db | PostgreSQL | Banco de dados |

A separação em containers permite que cada parte do sistema funcione de forma independente, facilitando manutenção, testes e execução.

---

# 6. Representação da Arquitetura

```txt
+--------------------------+
|        Frontend          |
|   HTML, CSS, JS, Nginx   |
|      localhost:3000      |
+------------+-------------+
             |
             | Requisições HTTP
             v
+--------------------------+
|         Backend          |
|         FastAPI          |
|      localhost:8000      |
+------------+-------------+
             |
             | SQLAlchemy
             v
+--------------------------+
|        PostgreSQL        |
|          db:5432         |
|    Volume persistente    |
+--------------------------+
```

---

# 7. Estrutura de Pastas

```txt
sistema-chamados-docker/
├── .env
├── docker-compose.yml
├── README.md
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       ├── database.py
│       ├── models.py
│       ├── schemas.py
│       └── routers/
│           ├── __init__.py
│           └── tickets.py
├── frontend/
│   ├── Dockerfile
│   └── index.html
└── docs/
    └── documentacao-academica.md
```

---

# 8. Funcionamento dos Containers

## 8.1 Container do Banco de Dados

O container `db` utiliza a imagem oficial do PostgreSQL. Ele é responsável por armazenar os dados dos chamados técnicos.

Esse serviço possui:

- banco de dados chamado `chamados_db`;
- usuário `postgres`;
- senha `postgres`;
- volume persistente;
- healthcheck para verificar se o banco está pronto.

O volume utilizado permite que os dados não sejam perdidos quando os containers são parados.

## 8.2 Container do Backend

O container `backend` executa a aplicação FastAPI. Ele é responsável por receber as requisições, validar os dados, executar operações no banco e retornar respostas para o frontend.

Principais responsabilidades do backend:

- criar chamados;
- listar chamados;
- buscar chamados por ID;
- atualizar chamados;
- excluir chamados;
- retornar estatísticas;
- conectar-se ao PostgreSQL;
- disponibilizar documentação Swagger.

## 8.3 Container do Frontend

O container `frontend` utiliza Nginx para servir a interface web. A tela foi desenvolvida com HTML, CSS e JavaScript.

Principais responsabilidades do frontend:

- exibir o formulário de cadastro;
- exibir o dashboard de estatísticas;
- listar os chamados;
- aplicar filtros;
- enviar requisições para a API;
- atualizar status;
- excluir chamados.

---

# 9. Funcionalidades Implementadas

| Funcionalidade | Descrição |
|---|---|
| Cadastro de chamados | Permite criar novos chamados técnicos |
| Listagem de chamados | Exibe os chamados cadastrados |
| Atualização de status | Permite marcar como aberto, em andamento ou resolvido |
| Exclusão de chamados | Remove chamados do banco de dados |
| Filtro por status | Filtra chamados por situação atual |
| Filtro por prioridade | Filtra chamados por baixa, média ou alta |
| Filtro por categoria | Filtra chamados por hardware, software, rede, acesso ou outros |
| Filtro por responsável | Busca chamados por responsável técnico |
| Dashboard | Exibe estatísticas gerais do sistema |
| Swagger | Documenta automaticamente os endpoints da API |

---

# 10. Regras do Sistema

Algumas regras foram utilizadas para manter o funcionamento consistente:

- todo chamado novo começa com status `aberto`;
- todo chamado precisa ter título, descrição e solicitante;
- a prioridade padrão é `media`;
- a categoria padrão é `hardware`;
- quando nenhum responsável é informado, o chamado fica como `Não atribuído`;
- chamados resolvidos continuam aparecendo como histórico;
- os filtros apenas alteram a visualização, sem apagar dados;
- a exclusão remove definitivamente o chamado do banco.

---

# 11. Categorias

As categorias disponíveis são:

| Categoria | Exemplo |
|---|---|
| Hardware | Computador, monitor, teclado, mouse |
| Software | Sistema travando, erro em programa |
| Rede | Internet, Wi-Fi, conexão |
| Acesso | Login, senha, permissão |
| Outros | Problemas diversos |

---

# 12. Prioridades

As prioridades disponíveis são:

| Prioridade | Descrição |
|---|---|
| Baixa | Problema simples, sem urgência |
| Média | Problema relevante, mas controlado |
| Alta | Problema urgente ou que impede funcionamento |

---

# 13. Status

Os status disponíveis são:

| Status | Descrição |
|---|---|
| Aberto | Chamado criado e aguardando atendimento |
| Em andamento | Chamado sendo tratado |
| Resolvido | Chamado finalizado |

---

# 14. Banco de Dados

A aplicação utiliza PostgreSQL como banco de dados relacional.

A tabela principal é `tickets`.

| Campo | Tipo | Descrição |
|---|---|---|
| id | integer | Identificador único |
| title | string | Título do chamado |
| description | text | Descrição do problema |
| requester | string | Solicitante |
| category | string | Categoria do chamado |
| assigned_to | string | Responsável técnico |
| priority | string | Prioridade |
| status | string | Status atual |
| created_at | datetime | Data de criação |
| updated_at | datetime | Data da última atualização |

---

# 15. Endpoints da API

## 15.1 Health Check

```http
GET /health
```

Retorna o status da API.

Exemplo:

```json
{
  "status": "ok",
  "service": "backend"
}
```

## 15.2 Criar Chamado

```http
POST /tickets/
```

Exemplo de requisição:

```json
{
  "title": "Computador não liga",
  "description": "O computador do laboratório não está ligando.",
  "requester": "Kaynan",
  "category": "hardware",
  "assigned_to": "Técnico de TI",
  "priority": "alta"
}
```

## 15.3 Listar Chamados

```http
GET /tickets/
```

Retorna todos os chamados cadastrados.

## 15.4 Buscar Chamado por ID

```http
GET /tickets/{ticket_id}
```

Exemplo:

```http
GET /tickets/1
```

## 15.5 Atualizar Chamado

```http
PATCH /tickets/{ticket_id}
```

Exemplo para alterar o status:

```json
{
  "status": "em_andamento"
}
```

Exemplo para resolver:

```json
{
  "status": "resolvido"
}
```

## 15.6 Excluir Chamado

```http
DELETE /tickets/{ticket_id}
```

Exemplo:

```http
DELETE /tickets/1
```

## 15.7 Estatísticas

```http
GET /tickets/stats
```

Exemplo de resposta:

```json
{
  "total": 2,
  "abertos": 0,
  "em_andamento": 1,
  "resolvidos": 1,
  "prioridade_baixa": 0,
  "prioridade_media": 1,
  "prioridade_alta": 1,
  "hardware": 1,
  "software": 1,
  "rede": 0,
  "acesso": 0,
  "outros": 0,
  "nao_atribuidos": 0
}
```

---

# 16. Filtros da API

O endpoint de listagem permite utilizar filtros.

## 16.1 Filtro por Status

```http
GET /tickets/?status=aberto
```

```http
GET /tickets/?status=em_andamento
```

```http
GET /tickets/?status=resolvido
```

## 16.2 Filtro por Prioridade

```http
GET /tickets/?priority=alta
```

```http
GET /tickets/?priority=media
```

```http
GET /tickets/?priority=baixa
```

## 16.3 Filtro por Categoria

```http
GET /tickets/?category=hardware
```

```http
GET /tickets/?category=software
```

```http
GET /tickets/?category=rede
```

## 16.4 Filtro por Responsável

```http
GET /tickets/?assigned_to=Tecnico
```

## 16.5 Combinação de Filtros

```http
GET /tickets/?status=em_andamento&priority=alta&category=software
```

---

# 17. Como Executar o Projeto

## 17.1 Pré-requisitos

É necessário ter instalado:

- Docker Desktop;
- Docker Compose.

No Windows, o Docker Desktop deve estar aberto antes da execução dos comandos.

## 17.2 Acessar a Pasta do Projeto

```bash
cd sistema-chamados-docker
```

## 17.3 Subir os Containers

```bash
docker compose up --build
```

Esse comando cria e inicia todos os serviços necessários.

## 17.4 Acessar o Frontend

```txt
http://localhost:3000
```

## 17.5 Acessar o Backend

```txt
http://localhost:8000
```

## 17.6 Acessar o Swagger

```txt
http://localhost:8000/docs
```

---

# 18. Portas Utilizadas

| Serviço | Porta local | Porta interna |
|---|---:|---:|
| frontend | 3000 | 80 |
| backend | 8000 | 8000 |
| db | 5432 | 5432 |

---

# 19. Persistência de Dados

O PostgreSQL utiliza um volume Docker chamado:

```txt
chamados_postgres_data
```

Esse volume mantém os dados salvos mesmo após parar os containers com:

```bash
docker compose down
```

Para remover também os dados do banco, utiliza-se:

```bash
docker compose down -v
```

---

# 20. Comunicação Entre Containers

A comunicação entre backend e banco acontece dentro da rede criada pelo Docker Compose.

O backend acessa o banco utilizando o nome do serviço:

```txt
db
```

A URL de conexão utilizada é:

```txt
postgresql+psycopg2://postgres:postgres@db:5432/chamados_db
```

Isso funciona porque, dentro da rede Docker, os serviços conseguem se comunicar usando seus nomes definidos no `docker-compose.yml`.

---

# 21. Testes Realizados

Os testes foram feitos manualmente pela interface web e pelo Swagger.

| Teste | Resultado esperado | Resultado |
|---|---|---|
| Abrir frontend | Interface carregada em localhost:3000 | Funcionou |
| Abrir Swagger | Documentação carregada em localhost:8000/docs | Funcionou |
| Criar chamado | Chamado salvo no banco | Funcionou |
| Listar chamados | Chamados exibidos na tela | Funcionou |
| Alterar para em andamento | Status atualizado | Funcionou |
| Alterar para resolvido | Status atualizado | Funcionou |
| Filtrar por status | Lista filtrada corretamente | Funcionou |
| Filtrar por prioridade | Lista filtrada corretamente | Funcionou |
| Filtrar por categoria | Lista filtrada corretamente | Funcionou |
| Buscar por responsável | Lista filtrada corretamente | Funcionou |
| Excluir chamado | Chamado removido | Funcionou |
| Ver estatísticas | Dashboard atualizado | Funcionou |

---

# 22. Prints do Sistema

Nesta seção são apresentados os principais registros visuais do sistema em funcionamento, demonstrando o frontend, a API, os endpoints e os containers executados pelo Docker Compose.

## 22.1 Dashboard do Sistema

![Dashboard do sistema](./imagens/01-frontend-dashboard.png)

A imagem acima apresenta o dashboard principal do sistema, contendo os indicadores gerais dos chamados técnicos, como total de chamados, chamados abertos, chamados em andamento, chamados resolvidos e distribuição por categoria.

---

## 22.2 Formulário de Cadastro de Chamados

![Formulário de cadastro](./imagens/02-formulario-cadastro.png)

A imagem acima mostra o formulário utilizado para cadastrar novos chamados técnicos. O formulário possui campos para título, solicitante, categoria, prioridade, responsável técnico e descrição do problema.

---

## 22.3 Listagem de Chamados

![Listagem de chamados](./imagens/03-listagem-chamados.png)

A imagem acima apresenta a listagem dos chamados cadastrados no sistema. Cada chamado exibe informações como título, descrição, solicitante, responsável técnico, categoria, prioridade, status, data de criação e data de atualização.

---

## 22.4 Filtros Funcionando

![Filtros funcionando](./imagens/04-filtros-funcionando.png)

A imagem acima demonstra o funcionamento dos filtros do sistema. A aplicação permite filtrar chamados por status, prioridade, categoria e responsável técnico.

---

## 22.5 Documentação Swagger da API

![Swagger da API](./imagens/05-swagger-api.png)

A imagem acima mostra a documentação automática da API, gerada pelo FastAPI por meio do Swagger. Nela é possível visualizar e testar os endpoints disponíveis.

---

## 22.6 Endpoint de Estatísticas

![Endpoint de estatísticas](./imagens/06-endpoint-stats.png)

A imagem acima apresenta o endpoint `/tickets/stats`, responsável por retornar as estatísticas utilizadas no dashboard do sistema.

---

## 22.7 Execução com Docker Compose

![Docker Compose no terminal](./imagens/07-docker-compose-terminal.png)

A imagem acima mostra a execução dos serviços por meio do comando `docker compose up --build`, responsável por construir e iniciar os containers da aplicação.

---

## 22.8 Containers em Execução

![Containers em execução](./imagens/08-docker-ps.png)

A imagem acima apresenta os containers ativos no Docker, incluindo frontend, backend e banco de dados PostgreSQL.

# 23. Problemas Encontrados Durante o Desenvolvimento

Durante o desenvolvimento, foram encontrados alguns problemas técnicos.

## 23.1 Docker Desktop não iniciado

No início, o terminal não conseguia se conectar ao Docker. O problema ocorreu porque o Docker Desktop não estava iniciado corretamente.

A solução foi abrir o Docker Desktop, aguardar sua inicialização e executar novamente os comandos.

## 23.2 Backend conectando antes do banco

O backend tentou se conectar ao PostgreSQL antes do banco estar pronto.

A solução foi adicionar um `healthcheck` ao serviço do banco e configurar o backend para depender do banco saudável.

## 23.3 Host `db` não encontrado

Também houve problema de conexão com o banco usando o host `db`.

A solução foi revisar o `docker-compose.yml`, garantir que backend e banco estavam na mesma rede e configurar corretamente a variável `DATABASE_URL`.

## 23.4 Alteração da tabela durante o desenvolvimento

Como novas colunas foram adicionadas ao modelo de chamado, foi necessário recriar o volume do banco durante o desenvolvimento.

Para isso, foi usado:

```bash
docker compose down -v
docker compose up --build
```

---

# 24. Comandos Úteis

## Subir containers

```bash
docker compose up --build
```

## Subir em segundo plano

```bash
docker compose up -d --build
```

## Parar containers

```bash
docker compose down
```

## Parar containers e apagar volumes

```bash
docker compose down -v
```

## Ver containers ativos

```bash
docker ps
```

## Ver logs do backend

```bash
docker compose logs backend
```

## Ver logs do banco

```bash
docker compose logs db
```

## Ver logs do frontend

```bash
docker compose logs frontend
```

---

# 25. Limitações do Projeto

A aplicação foi desenvolvida com foco acadêmico e funcional. Algumas limitações atuais são:

- não possui autenticação;
- não possui controle de usuários;
- não possui níveis de permissão;
- não possui upload de anexos;
- não possui histórico detalhado de alterações;
- não possui paginação;
- não possui deploy em nuvem;
- a edição completa do chamado ainda é feita pela API, não pela interface.

Essas limitações não impedem o funcionamento do sistema, mas representam oportunidades de melhoria.

---

# 26. Possíveis Melhorias Futuras

Algumas melhorias que poderiam ser adicionadas futuramente são:

- autenticação de usuários;
- cadastro de técnicos;
- cadastro de setores;
- histórico de alterações dos chamados;
- comentários internos no chamado;
- anexos;
- dashboard com gráficos;
- exportação em CSV;
- paginação;
- ordenação por prioridade ou data;
- testes automatizados;
- deploy em nuvem;
- integração com e-mail.

---

# 27. Conclusão

O projeto permitiu aplicar, de forma prática, conceitos importantes de Docker e Docker Compose. A aplicação foi dividida em múltiplos serviços, cada um executando em seu próprio container: frontend, backend e banco de dados.

O uso do Docker Compose facilitou a orquestração da aplicação, permitindo iniciar todos os serviços com um único comando. Além disso, a utilização de rede interna permitiu a comunicação entre os containers, enquanto o volume Docker garantiu a persistência dos dados no PostgreSQL.

O sistema desenvolvido apresenta uma funcionalidade realista de gerenciamento de chamados técnicos. Por meio dele, foi possível implementar cadastro, listagem, filtros, atualização de status, exclusão e estatísticas.

Dessa forma, o projeto atende ao objetivo de demonstrar uma aplicação funcional baseada em containers, com integração entre frontend, backend e banco de dados, utilizando Docker Compose como ferramenta principal de orquestração.

---

# Autor

**Kaynan Nascimento**
**Milena Ramos**
**Leonardo Neto**  
Curso: **Ciência da Computação**  
Disciplina: **Tópicos em Computação**  
Instituição: **FIB**