from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from sqlalchemy.exc import OperationalError

from app.database import Base, engine
from app.routers import tickets


def create_tables() -> None:
    """Create tables for the portfolio/demo environment.

    In a production-grade system this would usually be handled by Alembic
    migrations, but automatic table creation keeps this project simple to run
    as a portfolio/demo deployment.
    """
    try:
        Base.metadata.create_all(bind=engine)
    except OperationalError as error:
        raise RuntimeError(
            "Não foi possível conectar/criar as tabelas do banco. "
            "Configure DATABASE_URL com um PostgreSQL externo na Vercel."
        ) from error


@asynccontextmanager
async def lifespan(_app: FastAPI):
    create_tables()
    yield


def create_app() -> FastAPI:
    fastapi_app = FastAPI(
        title="Sistema de Chamados Técnicos",
        description="API para gerenciamento de chamados técnicos com FastAPI, SQLAlchemy e deploy preparado para Vercel.",
        version="1.0.0",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
        lifespan=lifespan,
    )

    fastapi_app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Production/Vercel API path.
    fastapi_app.include_router(tickets.router, prefix="/api")

    # Backward-compatible local API path, useful for manual testing.
    fastapi_app.include_router(tickets.router)

    @fastapi_app.get("/", include_in_schema=False)
    def frontend_redirect():
        # If the Python function ever receives the root request on Vercel,
        # redirect to the static file served from public/index.html instead
        # of returning the API JSON fallback.
        return RedirectResponse(url="/index.html", status_code=307)

    @fastapi_app.get("/api")
    def api_root():
        return {
            "message": "Sistema de Chamados Técnicos API",
            "status": "online",
            "docs": "/api/docs",
            "health": "/api/health",
        }

    @fastapi_app.get("/api/health")
    def health_check():
        return {
            "status": "ok",
            "service": "chamados-api",
        }

    @fastapi_app.get("/health", include_in_schema=False)
    def legacy_health_check():
        return health_check()

    return fastapi_app
