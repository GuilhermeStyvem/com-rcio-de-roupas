from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional, List
from datetime import datetime


# ═══════════════════════════════════════════════════
#  CLIENTE
# ═══════════════════════════════════════════════════

class ClienteCreate(BaseModel):
    """Dados para cadastrar um novo cliente."""
    nome: str
    email: EmailStr
    senha: str

    @field_validator("senha")
    @classmethod
    def senha_minima(cls, v: str) -> str:
        if len(v) < 6:
            raise ValueError("A senha deve ter no mínimo 6 caracteres")
        return v


class ClienteUpdate(BaseModel):
    """Dados para atualizar um cliente (todos opcionais)."""
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    senha: Optional[str] = None


class ClienteOut(BaseModel):
    """Dados do cliente retornados pela API (sem senha)."""
    id: int
    nome: str
    email: str
    created_at: datetime

    model_config = {"from_attributes": True}


# ═══════════════════════════════════════════════════
#  AUTENTICAÇÃO
# ═══════════════════════════════════════════════════

class LoginData(BaseModel):
    """Credenciais para login."""
    email: EmailStr
    senha: str


class Token(BaseModel):
    """Token JWT retornado após login."""
    access_token: str
    token_type: str


# ═══════════════════════════════════════════════════
#  ROUPA
# ═══════════════════════════════════════════════════

class RoupaCreate(BaseModel):
    """Dados para cadastrar uma roupa."""
    nome: str
    tamanho: str
    cor: str
    material: Optional[str] = None
    quantidade_estoque: int = 0
    produto_id: int

    @field_validator("tamanho")
    @classmethod
    def tamanho_valido(cls, v: str) -> str:
        permitidos = {"PP", "P", "M", "G", "GG", "XGG", "ÚNICO"}
        if v.upper() not in permitidos:
            raise ValueError(f"Tamanho inválido. Use: {', '.join(sorted(permitidos))}")
        return v.upper()

    @field_validator("quantidade_estoque")
    @classmethod
    def estoque_positivo(cls, v: int) -> int:
        if v < 0:
            raise ValueError("Estoque não pode ser negativo")
        return v


class RoupaUpdate(BaseModel):
    """Dados para atualizar uma roupa (todos opcionais)."""
    nome: Optional[str] = None
    tamanho: Optional[str] = None
    cor: Optional[str] = None
    material: Optional[str] = None
    quantidade_estoque: Optional[int] = None
    produto_id: Optional[int] = None


class RoupaOut(BaseModel):
    """Dados da roupa retornados pela API."""
    id: int
    nome: str
    tamanho: str
    cor: str
    material: Optional[str]
    quantidade_estoque: int
    produto_id: int
    created_at: datetime

    model_config = {"from_attributes": True}


# ═══════════════════════════════════════════════════
#  PRODUTO
# ═══════════════════════════════════════════════════

class ProdutoCreate(BaseModel):
    """Dados para cadastrar um produto."""
    nome: str
    descricao: Optional[str] = None
    preco: float
    categoria: str

    @field_validator("preco")
    @classmethod
    def preco_positivo(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("O preço deve ser maior que zero")
        return v


class ProdutoUpdate(BaseModel):
    """Dados para atualizar um produto (todos opcionais)."""
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco: Optional[float] = None
    categoria: Optional[str] = None


class ProdutoOut(BaseModel):
    """Dados do produto retornados pela API."""
    id: int
    nome: str
    descricao: Optional[str]
    preco: float
    categoria: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ProdutoComRoupas(ProdutoOut):
    """Produto com a lista completa de roupas vinculadas."""
    roupas: List[RoupaOut] = []
