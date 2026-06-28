from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from database import get_db
import models

# ─── Configurações JWT ────────────────────────────────────────────────────────
# Em produção, mova essa chave para uma variável de ambiente (.env)
SECRET_KEY = "loja-virtual-chave-super-secreta-2024"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60  # token expira em 1 hora

# ─── Contexto de hashing ──────────────────────────────────────────────────────
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Esquema Bearer: o Swagger vai pedir só o token, sem formulário de login
http_bearer = HTTPBearer()


# ─── Funções auxiliares ───────────────────────────────────────────────────────

def verificar_senha(senha_plain: str, senha_hash: str) -> bool:
    """Compara a senha em texto puro com o hash armazenado."""
    return pwd_context.verify(senha_plain, senha_hash)


def hash_senha(senha: str) -> str:
    """Gera o hash bcrypt de uma senha."""
    return pwd_context.hash(senha)


def criar_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Cria e assina um token JWT com os dados fornecidos."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (
        expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode["exp"] = expire
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# ─── Dependência de autenticação ──────────────────────────────────────────────

def get_cliente_atual(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    db: Session = Depends(get_db),
) -> models.Cliente:
    """
    Dependência injetada nas rotas protegidas.
    Decodifica o token JWT e retorna o cliente autenticado.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token inválido ou expirado. Faça login novamente.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        token = credentials.credentials  # extrai só o token do header
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    cliente = (
        db.query(models.Cliente).filter(models.Cliente.email == email).first()
    )
    if cliente is None:
        raise credentials_exception

    return cliente