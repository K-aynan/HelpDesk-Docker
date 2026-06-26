# Sistema de Chamados Técnicos — Deploy Vercel

Projeto de portfólio com **FastAPI + SQLAlchemy + PostgreSQL externo + frontend estático**.

## Estrutura para Vercel

```txt
sistema-chamados-vercel/
├── api/
│   └── index.py              # única função Python exposta pela Vercel
├── app/
│   ├── main.py               # factory FastAPI: create_app()
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routers/
│       └── tickets.py
├── public/
│   └── index.html            # frontend servido pela Vercel
├── requirements.txt
├── vercel.json
├── .python-version
├── .env.example
└── README.md
```

## Por que não existe pasta `build`?

Este frontend é HTML/CSS/JavaScript puro. Nesse tipo de projeto, a Vercel serve os arquivos estáticos diretamente a partir da pasta `public/`.

Pasta `build` ou `dist` só aparece quando o frontend usa um bundler/framework, como React com Vite, Create React App, Next.js etc.

## Rotas no deploy

- `/` → frontend estático
- `/index.html` → frontend estático
- `/api` → raiz da API
- `/api/health` → health check
- `/api/docs` → Swagger/OpenAPI
- `/api/tickets/` → chamados
- `/api/tickets/stats` → estatísticas

## Variáveis de ambiente

Na Vercel, configure `DATABASE_URL` apontando para um PostgreSQL externo:

```env
DATABASE_URL=postgresql://USER:PASSWORD@HOST:PORT/DATABASE?sslmode=require
```

Você pode usar Neon, Supabase, Railway, Render ou outro PostgreSQL externo.

## Como subir

1. Faça upload deste projeto para um repositório no GitHub.
2. Importe o repositório na Vercel.
3. Deixe o **Root Directory** apontando para a raiz onde estão `api/`, `app/`, `public/` e `vercel.json`.
4. Configure `DATABASE_URL` em **Settings > Environment Variables**.
5. Faça redeploy.

## Teste local

```bash
pip install -r requirements.txt
uvicorn api.index:app --reload
```

Depois acesse:

```txt
http://127.0.0.1:8000/index.html
http://127.0.0.1:8000/api/docs
```

Observação: localmente, `uvicorn` executa só a API. A Vercel é quem serve `public/index.html` como arquivo estático no deploy.
