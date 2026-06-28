from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
import models  # noqa: F401 — importado para registrar os models no SQLAlchemy
from routers import auth, clientes, produtos, roupas

# ─── Cria as tabelas no banco de dados (se não existirem) ─────────────────────
Base.metadata.create_all(bind=engine)

# ─── Aplicação FastAPI ────────────────────────────────────────────────────────
app = FastAPI(
    title="Loja Virtual de Roupas",
    description=(
        "API REST para gerenciamento de uma loja virtual de roupas. "
        "Permite cadastro de clientes, autenticação JWT e CRUD completo "
        "de produtos e roupas."
    ),
    version="1.0.0",
    contact={"name": "Faculdade CCI — ADS"},
)

# ─── CORS (libera o frontend em desenvolvimento) ──────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # em produção: liste só o domínio do frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Routers ──────────────────────────────────────────────────────────────────
app.include_router(auth.router)
app.include_router(clientes.router)
app.include_router(produtos.router)
app.include_router(roupas.router)


# ─── Rota raiz ────────────────────────────────────────────────────────────────
@app.get("/", tags=["Root"])
def root():
    return {
        "mensagem": "Bem-vindo à API da Loja Virtual de Roupas 👗",
        "docs": "/docs",
        "redoc": "/redoc",
    }
