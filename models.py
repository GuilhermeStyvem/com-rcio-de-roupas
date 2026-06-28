from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class Cliente(Base):
    """Tabela de clientes da loja."""
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    senha_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


class Produto(Base):
    """Tabela de produtos (ex: Camiseta Polo, Calça Jeans)."""
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    descricao = Column(Text, nullable=True)
    preco = Column(Float, nullable=False)
    categoria = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Um produto tem várias roupas (variações de tamanho/cor)
    roupas = relationship("Roupa", back_populates="produto", cascade="all, delete-orphan")


class Roupa(Base):
    """Tabela de roupas — variações específicas de um produto (tamanho, cor, etc.)."""
    __tablename__ = "roupas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    tamanho = Column(String(10), nullable=False)   # P, M, G, GG, XGG
    cor = Column(String(50), nullable=False)
    material = Column(String(100), nullable=True)
    quantidade_estoque = Column(Integer, default=0, nullable=False)
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relacionamento: cada roupa pertence a um produto
    produto = relationship("Produto", back_populates="roupas")
