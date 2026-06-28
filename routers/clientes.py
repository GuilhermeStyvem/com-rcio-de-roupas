from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import models
import schemas
from auth import get_cliente_atual, hash_senha

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.get(
    "/",
    response_model=List[schemas.ClienteOut],
    summary="Listar todos os clientes",
)
def listar_clientes(
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),  # rota protegida
):
    """Retorna a lista de todos os clientes cadastrados. Requer autenticação."""
    return db.query(models.Cliente).all()


@router.get(
    "/{cliente_id}",
    response_model=schemas.ClienteOut,
    summary="Buscar cliente por ID",
)
def obter_cliente(
    cliente_id: int,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),
):
    """Retorna os dados de um cliente específico. Requer autenticação."""
    cliente = db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado.",
        )
    return cliente


@router.put(
    "/{cliente_id}",
    response_model=schemas.ClienteOut,
    summary="Atualizar cliente",
)
def atualizar_cliente(
    cliente_id: int,
    dados: schemas.ClienteUpdate,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),
):
    """Atualiza os dados de um cliente. Requer autenticação."""
    cliente = db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado.",
        )

    if dados.nome is not None:
        cliente.nome = dados.nome

    if dados.email is not None:
        # Garante que o novo e-mail não pertença a outro cliente
        conflito = (
            db.query(models.Cliente)
            .filter(
                models.Cliente.email == dados.email,
                models.Cliente.id != cliente_id,
            )
            .first()
        )
        if conflito:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Este e-mail já está em uso por outro cliente.",
            )
        cliente.email = dados.email

    if dados.senha is not None:
        cliente.senha_hash = hash_senha(dados.senha)

    db.commit()
    db.refresh(cliente)
    return cliente


@router.delete(
    "/{cliente_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Excluir cliente",
)
def deletar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db),
    _: models.Cliente = Depends(get_cliente_atual),
):
    """Remove um cliente do sistema. Requer autenticação."""
    cliente = db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado.",
        )
    db.delete(cliente)
    db.commit()
