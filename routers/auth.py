from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas
from auth import hash_senha, verificar_senha, criar_token

router = APIRouter(prefix="/auth", tags=["Autenticação"])


@router.post(
    "/register",
    response_model=schemas.ClienteOut,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar novo cliente",
)
def register(dados: schemas.ClienteCreate, db: Session = Depends(get_db)):
    """
    Cadastra um novo cliente na plataforma.
    Retorna os dados do cliente criado (sem a senha).
    """
    # Verifica se o e-mail já está cadastrado
    if db.query(models.Cliente).filter(models.Cliente.email == dados.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="E-mail já cadastrado. Use outro ou faça login.",
        )

    novo_cliente = models.Cliente(
        nome=dados.nome,
        email=dados.email,
        senha_hash=hash_senha(dados.senha),
    )
    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)
    return novo_cliente


@router.post(
    "/login",
    response_model=schemas.Token,
    summary="Login do cliente",
)
def login(dados: schemas.LoginData, db: Session = Depends(get_db)):
    """
    Autentica um cliente e retorna um token JWT.
    Use o token no header: `Authorization: Bearer <token>`
    """
    cliente = (
        db.query(models.Cliente).filter(models.Cliente.email == dados.email).first()
    )

    if not cliente or not verificar_senha(dados.senha, cliente.senha_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = criar_token({"sub": cliente.email})
    return {"access_token": token, "token_type": "bearer"}
